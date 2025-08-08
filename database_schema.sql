
CREATE TABLE user (
	id INTEGER NOT NULL, 
	username VARCHAR(50) NOT NULL, 
	password VARCHAR(200) NOT NULL, 
	PRIMARY KEY (id), 
	UNIQUE (username)
)

;


CREATE TABLE game (
	id INTEGER NOT NULL, 
	player1_id INTEGER, 
	player2_id INTEGER, 
	status VARCHAR(20), 
	winner_id INTEGER, 
	board VARCHAR(9), 
	PRIMARY KEY (id), 
	FOREIGN KEY(player1_id) REFERENCES user (id), 
	FOREIGN KEY(player2_id) REFERENCES user (id)
)

;


CREATE TABLE move (
	id INTEGER NOT NULL, 
	game_id INTEGER, 
	player_id INTEGER, 
	position INTEGER, 
	move_order INTEGER, 
	PRIMARY KEY (id), 
	FOREIGN KEY(game_id) REFERENCES game (id), 
	FOREIGN KEY(player_id) REFERENCES user (id)
)

;

