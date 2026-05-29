from flask import Flask, jsonify, request, send_from_directory
import mysql.connector
from pymongo import MongoClient
import os

app = Flask(__name__, static_folder='../frontend')

# ── DB connections ──────────────────────────────────────────────────
def get_sql():
    return mysql.connector.connect(
        host=os.getenv('DB_HOST', 'mariadb'),
        port=int(os.getenv('DB_PORT', 3306)),
        database=os.getenv('DB_NAME', 'lernplattform'),
        user=os.getenv('DB_USER', 'appuser'),
        password=os.getenv('DB_PASS', 'apppass')
    )

def get_mongo():
    client = MongoClient(os.getenv('MONGO_URI',
        'mongodb://mongouser:mongopass@mongodb:27017/lernplattform?authSource=admin'))
    return client['lernplattform']


# ══════════════════════════════════════════════════════════════════════
# MURAD + DMYTRO – generate random data
# ══════════════════════════════════════════════════════════════════════
@app.route('/api/generate', methods=['POST'])
def generate():
    pass  # Murad + Dmytro write here
    //hello_world


# ══════════════════════════════════════════════════════════════════════
# MURAD + DMYTRO – migrate SQL → MongoDB
# ══════════════════════════════════════════════════════════════════════
@app.route('/api/migrate', methods=['POST'])
def migrate():
    pass  # Murad + Dmytro write here


# ══════════════════════════════════════════════════════════════════════
# MURAD – UC1 Kursanmeldung
# ══════════════════════════════════════════════════════════════════════

# SQL
@app.route('/api/sql/enrol', methods=['POST'])
def enrol():
    pass  # Murad writes here

@app.route('/api/sql/report1')
def report1():
    pass  # Murad writes here

# MongoDB
@app.route('/api/mongo/enrol', methods=['POST'])
def mongo_enrol():
    pass  # Murad writes here

@app.route('/api/mongo/report1')
def mongo_report1():
    pass  # Murad writes here


# ══════════════════════════════════════════════════════════════════════
# DMYTRO – UC2 Lektion hinzufügen
# ══════════════════════════════════════════════════════════════════════

# SQL
@app.route('/api/sql/add-lesson', methods=['POST'])
def add_lesson():
    pass  # Dmytro writes here

@app.route('/api/sql/report2')
def report2():
    pass  # Dmytro writes here

# MongoDB
@app.route('/api/mongo/add-lesson', methods=['POST'])
def mongo_add_lesson():
    pass  # Dmytro writes here

@app.route('/api/mongo/report2')
def mongo_report2():
    pass  # Dmytro writes here


# ══════════════════════════════════════════════════════════════════════
# SINA – UC3 Kurs verwalten
# ══════════════════════════════════════════════════════════════════════

# SQL
@app.route('/api/sql/create-course', methods=['POST'])
def create_course():
    pass  

@app.route('/api/sql/edit-course', methods=['POST'])
def edit_course():
    pass 

@app.route('/api/sql/report3')
def report3():
    pass  

# MongoDB
@app.route('/api/mongo/create-course', methods=['POST'])
def mongo_create_course():
    pass  

@app.route('/api/mongo/edit-course', methods=['POST'])
def mongo_edit_course():
    pass  

@app.route('/api/mongo/report3')
def mongo_report3():
    pass  # test

# ══════════════════════════════════════════════════════════════════════
# Serve frontend
# ══════════════════════════════════════════════════════════════════════

@app.route('/')
def serve():
    return send_from_directory(app.static_folder, 'index.html')


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000, debug=True)