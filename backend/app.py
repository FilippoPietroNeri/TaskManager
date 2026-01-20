from flask import Flask, jsonify, request
from flask_cors import CORS
from db_wrapper import DBManager
from dotenv import load_dotenv
import os

load_dotenv()
app = Flask(__name__)
CORS(app) # Fondamentale per permettere ad Angular di comunicare con Flask

# Sostituisci con le tue credenziali Aiven
db = DBManager(
    host=os.getenv('DB_HOST'),
    user=os.getenv('DB_USER'),
    password=os.getenv('DB_PASSWORD'),
    database=os.getenv('DB_NAME'),
    port=os.getenv('DB_PORT')
)

@app.route('/tasks', methods=['GET'])
def get_tasks():
    return jsonify(db.get_all_tasks())

@app.route('/tasks', methods=['POST'])
def add_task():
    data = request.json
    db.add_task(data['title'])
    return jsonify({"message": "Task aggiunto"}), 201

@app.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    db.delete_task(task_id)
    return jsonify({"message": "Task eliminato"})

with app.app_context():
    db.create_table()

if __name__ == '__main__':
    app.run(debug=True)