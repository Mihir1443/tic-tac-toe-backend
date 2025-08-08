#  Tic-Tac-Toe Backend (Flask)

A fully functional backend for a two-player Tic-Tac-Toe game built with **Python Flask**, featuring user authentication, game logic, move tracking, history, and profile updates.

---

##  Tech Stack

- Python 3.x
- Flask
- Flask-JWT-Extended
- Flask-SQLAlchemy
- SQLite (via SQLAlchemy ORM)

---

##  Features Implemented

-  User Registration & Login with JWT Authentication
-  Start a New Game Between Two Users
-  Make Moves with Turn Validation
-  Game State Management (Win/Draw Detection)
-  Game History with Timeline
-  Profile Update (Username/Password)

---

##  Project Structure

```
tic-tac-toe-backend/
├── app.py                  # Main Flask app with all routes
├── models.py               # Database models for User, Game, Move
├── extensions.py           # DB extension initialization
├── utils/
│   └── game_logic.py       # Winner checking logic
├── instance/
│   └── tic_tac_toe.db      # SQLite database (auto-created)
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation
```

---

##  Setup Instructions

1. **Clone the Repository**
```bash
git clone <your-repo-url>
cd tic-tac-toe-backend
```

2. **Create Virtual Environment & Install Dependencies**
```bash
python -m venv venv
venv\Scripts\activate     # For Windows
pip install -r requirements.txt
```

3. **Run the Flask App**
```bash
python app.py
```

Flask will start at `http://127.0.0.1:5000`.

---

##  API Endpoints

### 1. `/register` → Register a User
- **Method**: POST  
- **Body**:
```json
{ "username": "mihir", "password": "1234" }
```

---

### 2. `/login` → Login and get JWT token
- **Method**: POST  
- **Body**:
```json
{ "username": "mihir", "password": "1234" }
```

Returns:
```json
{ "token": "<JWT_TOKEN>" }
```

---

### 3. `/game/start` → Start a New Game
- **Method**: POST  
- **Headers**: Authorization: Bearer `<token>`  
- **Body**:
```json
{ "player2_id": 2 }
```

---

### 4. `/game/move` → Make a Move
- **Method**: POST  
- **Headers**: Authorization: Bearer `<token>`  
- **Body**:
```json
{ "game_id": 1, "position": 0 }
```

---

### 5. `/game/history` → Game History of User
- **Method**: GET  
- **Headers**: Authorization: Bearer `<token>`

---

### 6. `/user/update` → Update Username or Password
- **Method**: PUT  
- **Headers**: Authorization: Bearer `<token>`  
- **Body** (any or both fields):
```json
{ "username": "newname", "password": "newpass" }
```

---

##  Game Board Mapping

```
 0 | 1 | 2
-----------
 3 | 4 | 5
-----------
 6 | 7 | 8
```

---

##  Submitted on: August 07, 2025

---



Name: Mihir Prajapati  
---
