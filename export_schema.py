from flask import Flask
from app import app, db
from models import User, Game, Move
from sqlalchemy.schema import CreateTable

with app.app_context():
    with open("database_schema.sql", "w") as f:
        for table in [User.__table__, Game.__table__, Move.__table__]:
            f.write(str(CreateTable(table).compile(db.engine)))
            f.write(";\n\n")

print("database_schema.sql file generated.")
