from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
import os

app = Flask(__name__)
CORS(app)

DB_PATH = os.path.join(os.path.dirname(__file__), "database.db")

def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS people (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                subject TEXT NOT NULL,
                marks INTEGER NOT NULL
            )
        """)

init_db()

@app.route("/add", methods=["POST"])
def add_person():
    data = request.json
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("INSERT INTO people (name, subject, marks) VALUES (?, ?, ?)",
                     (data["name"], data["subject"], int(data["marks"])))
    return jsonify({"message": "Person added"}), 201

@app.route("/list", methods=["GET"])
def list_people():
    with sqlite3.connect(DB_PATH) as conn:
        rows = conn.execute("SELECT * FROM people").fetchall()
    return jsonify([{"id": row[0], "name": row[1], "subject": row[2], "marks": row[3]} for row in rows])

@app.route("/delete/<int:id>", methods=["DELETE"])
def delete_person(id):
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("DELETE FROM people WHERE id = ?", (id,))
    return jsonify({"message": "Deleted"}), 200

if __name__ == "__main__":
    app.run(debug=True)
