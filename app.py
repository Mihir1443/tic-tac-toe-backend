from flask import Flask, request, jsonify
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
from extensions import db
from models import User, Game, Move
from utils.game_logic import check_winner

app = Flask(__name__)

# Configurations
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tic_tac_toe.db'
app.config['SECRET_KEY'] = 'your_secret_key'
app.config['JWT_SECRET_KEY'] = 'jwt_secret_key'

db.init_app(app)
jwt = JWTManager(app)  

@app.route('/')
def home():
    return "Tic Tac Toe Backend is Running!"

# Register Route
@app.route('/register', methods=['POST'])
def register():
    data = request.json
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({'message': 'Username and password are required'}), 400

    if User.query.filter_by(username=username).first():
        return jsonify({'message': 'Username already exists'}), 400

    user = User(username=username)
    user.set_password(password)
    db.session.add(user)
    db.session.commit()

    return jsonify({'message': 'User registered successfully'}), 201

# Login Route
@app.route('/login', methods=['POST'])
def login():
    data = request.json
    username = data.get('username')
    password = data.get('password')

    user = User.query.filter_by(username=username).first()
    if not user or not user.check_password(password):
        return jsonify({'message': 'Invalid credentials'}), 401

    # Identity must be a string for JWT
    token = create_access_token(identity=str(user.id))
    return jsonify({'token': token}), 200

# Start Game
@app.route('/game/start', methods=['POST'])
@jwt_required()
def start_game():
    data = request.json
    player2_id = data.get('player2_id')
    current_user_id = int(get_jwt_identity())  # Convert back to int

    if not player2_id or player2_id == current_user_id:
        return jsonify({'message': 'Invalid opponent'}), 400

    game = Game(player1_id=current_user_id, player2_id=player2_id)
    db.session.add(game)
    db.session.commit()

    return jsonify({'message': 'Game started', 'game_id': game.id})

# Make a Move
@app.route('/game/move', methods=['POST'])
@jwt_required()
def make_move():
    data = request.json
    game_id = data.get('game_id')
    position = data.get('position')
    current_user_id = int(get_jwt_identity())  # Convert back to int

    game = Game.query.get(game_id)
    if not game or game.status != 'ongoing':
        return jsonify({'message': 'Invalid or finished game'}), 400

    # Check if player is part of the game
    if current_user_id not in [game.player1_id, game.player2_id]:
        return jsonify({'message': 'You are not part of this game'}), 403

    # Validate position
    board = list(game.board)
    if position < 0 or position > 8 or board[position] != ' ':
        return jsonify({'message': 'Invalid position'}), 400

    # Determine symbol (X or O)
    symbol = 'X' if current_user_id == game.player1_id else 'O'
    board[position] = symbol
    game.board = "".join(board)

    # Save move
    move_order = Move.query.filter_by(game_id=game_id).count() + 1
    move = Move(game_id=game_id, player_id=current_user_id, position=position, move_order=move_order)
    db.session.add(move)

    # Check winner
    winner = check_winner(board)
    if winner:
        game.status = 'finished'
        game.winner_id = current_user_id
    elif ' ' not in board:
        game.status = 'finished'  # Draw

    db.session.commit()
    return jsonify({'message': 'Move successful', 'board': game.board, 'status': game.status})

#Game histroy
@app.route('/game/history', methods=['GET'])
@jwt_required()
def game_history():
    current_user_id = int(get_jwt_identity())
    games = Game.query.filter((Game.player1_id == current_user_id) | (Game.player2_id == current_user_id)).all()

    history = []
    for game in games:
        # Find opponent
        opponent_id = game.player2_id if game.player1_id == current_user_id else game.player1_id
        opponent = User.query.get(opponent_id)

        # Determine result
        if game.status != 'finished':
            result = 'ongoing'
        elif game.winner_id is None:
            result = 'draw'
        elif game.winner_id == current_user_id:
            result = 'win'
        else:
            result = 'loss'

        # Get move timeline
        moves = Move.query.filter_by(game_id=game.id).order_by(Move.move_order).all()
        move_list = [{'player_id': move.player_id, 'position': move.position, 'move_order': move.move_order} for move in moves]

        history.append({
            'game_id': game.id,
            'opponent': opponent.username if opponent else 'Unknown',
            'result': result,
            'moves': move_list
        })

    return jsonify({'history': history})

#User update
@app.route('/user/update', methods=['PUT'])
@jwt_required()
def update_profile():
    current_user_id = int(get_jwt_identity())
    user = User.query.get(current_user_id)
    data = request.json

    new_username = data.get('username')
    new_password = data.get('password')

    if new_username:
        # Check if username exists
        if User.query.filter_by(username=new_username).first():
            return jsonify({'message': 'Username already taken'}), 400
        user.username = new_username

    if new_password:
        user.set_password(new_password)

    db.session.commit()
    return jsonify({'message': 'Profile updated successfully'})

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
