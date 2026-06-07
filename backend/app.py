from flask import Flask, jsonify, request, send_from_directory
import mysql.connector
from pymongo import MongoClient
import os

app = Flask(__name__, static_folder='../frontend', static_url_path='')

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
    try:
        conn = get_sql()
        cursor = conn.cursor()

        # Clear existing data
        cursor.execute("SET FOREIGN_KEY_CHECKS = 0;")
        tables = [
            "setztvoraus",
            "Zeugnis",
            "Ressource",
            "Lektion",
            "meldetsichan",
            "verwaltet",
            "Student",
            "Lehrer",
            "Kurs",
            "Benutzer"
        ]
        for table in tables:
            cursor.execute(f"DELETE FROM {table};")
        cursor.execute("SET FOREIGN_KEY_CHECKS = 1;")

        # Benutzer: Students
        students_users = [
            (101, "Dmytro Kostariev", 22, "dmytro.kostariev@student.univie.ac.at", "pass101"),
            (102, "Murad Alhajmurad", 23, "murad.alhajmurad@student.univie.ac.at", "pass102"),
            (103, "Seyedsina Shariatzadeh", 24, "seyedsina.shariatzadeh@student.univie.ac.at", "pass103"),
            (104, "Lisa Huber", 21, "lisa.huber@student.univie.ac.at", "pass104"),
            (105, "Paul Steiner", 22, "paul.steiner@student.univie.ac.at", "pass105"),
            (106, "Nina Weiss", 23, "nina.weiss@student.univie.ac.at", "pass106")
        ]

        # Benutzer: Teachers
        teacher_users = [
            (501, "Sina", 25, "sina@mail.com", "1234"),
            (502, "Paul", 34, "paul@mail.com", "12345")
        ]

        cursor.executemany(
            "INSERT INTO Benutzer (UserID, Name, `Alter`, EMail, Passwort) VALUES (%s, %s, %s, %s, %s)",
            students_users + teacher_users
        )

        # Student
        students = [
            (101, "aktiv", "2026-03-01"),
            (102, "aktiv", "2026-03-02"),
            (103, "aktiv", "2026-03-03"),
            (104, "aktiv", "2026-03-04"),
            (105, "aktiv", "2026-03-05"),
            (106, "aktiv", "2026-03-06")
        ]

        cursor.executemany(
            "INSERT INTO Student (StudentenID, Studienstatus, Einschreibedatum) VALUES (%s, %s, %s)",
            students
        )

        # Lehrer
        teachers = [
            (501, "Informatik", "PhD"),
            (502, "Mathe", "Master")
        ]

        cursor.executemany(
            "INSERT INTO Lehrer (LehrerID, Fachgebiet, Qualifikation) VALUES (%s, %s, %s)",
            teachers
        )

        # Kurs
        courses = [
            (201, "Programming 2", "Programmierung"),
            (202, "Database Systems", "Datenbanken"),
            (203, "Modelling", "Modellierung"),
            (204, "Foundations of Intelligent Systems", "Intelligente Systeme"),
            (205, "Software Engineering 1", "Software Engineering"),
            (206, "Mathematik 1", "Mathematik"),

            (301, "Programming 2", "Programmierung"),
            (302, "Database Systems", "Datenbanken"),
            (303, "Foundations of Intelligent Systems", "Intelligente Systeme"),
            (304, "Software Engineering 1", "Software Engineering"),
            (305, "Information Security Management", "IT-Sicherheit"),
            (306, "Statistics 1", "Statistik"),

            (601, "SQL Basic", "Datenbank System"),
            (602, "C++ Advanced", "Programmierung"),
            (603, "SQL Advanced", "Datenbank System")
        ]

        cursor.executemany(
            "INSERT INTO Kurs (KursID, Titel, Kategorie) VALUES (%s, %s, %s)",
            courses
        )

        # Kursanmeldungen
        registrations = [
            (101, 201),
            (102, 202),
            (103, 203),
            (104, 204),
            (105, 205),
            (106, 206)
        ]

        cursor.executemany(
            "INSERT INTO meldetsichan (StudentenID, KursID) VALUES (%s, %s)",
            registrations
        )

        # Voraussetzungen
        prerequisites = [
            (202, 201),
            (203, 202),
            (204, 202),
            (205, 203),
            (206, 201),
            (206, 202)
        ]

        cursor.executemany(
            "INSERT INTO setztvoraus (KursID, VoraussetzungKursID) VALUES (%s, %s)",
            prerequisites
        )

        # Lektionen
        lessons = [
            (1, "Control Structures and Methods", 301),
            (1, "Entity-Relationship Modelling", 302),
            (1, "Knowledge Representation", 303),
            (1, "Requirements Engineering", 304),
            (1, "Risk Management and Security Policies", 305),
            (1, "Probability and Descriptive Statistics", 306)
        ]

        cursor.executemany(
            "INSERT INTO Lektion (LektionNummer, Titel, KursID) VALUES (%s, %s, %s)",
            lessons
        )

        # Ressourcen
        resources = [
            (401, "control_structures_slides.pdf", "pdf", "2026-03-01", 1200, 1, 301),
            (402, "er_model_diagram.png", "png", "2026-03-02", 980, 1, 302),
            (403, "knowledge_representation_handout.pdf", "pdf", "2026-03-03", 1100, 1, 303),
            (404, "requirements_checklist.docx", "docx", "2026-03-04", 760, 1, 304),
            (405, "security_policies_overview.pptx", "pptx", "2026-03-05", 1500, 1, 305),
            (406, "statistics_dataset.csv", "csv", "2026-03-06", 530, 1, 306)
        ]

        cursor.executemany(
            """
            INSERT INTO Ressource
            (RessourcenID, Dateiname, Dateityp, Uploaddatum, Dateigroesse, LektionNummer, KursID)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            """,
            resources
        )

        # Lehrer verwaltet Kurs
        managed_courses = [
            (501, 601),
            (501, 602),
            (502, 602),
            (501, 603)
        ]

        cursor.executemany(
            "INSERT INTO verwaltet (LehrerID, KursID) VALUES (%s, %s)",
            managed_courses
        )

        conn.commit()
        cursor.close()
        conn.close()

        return jsonify({
            "success": True,
            "message": "Random test data generated successfully."
        })

    except Exception as e:
        return jsonify({
            "success": False,
            "message": str(e)
        }), 500


# ══════════════════════════════════════════════════════════════════════
# MURAD + DMYTRO – migrate SQL → MongoDB
# ══════════════════════════════════════════════════════════════════════
@app.route('/api/migrate', methods=['POST'])
def migrate():
    try:
        sql = get_sql()
        cursor = sql.cursor(dictionary=True)
        mongo = get_mongo()

        # Clear MongoDB first
        mongo["users"].delete_many({})
        mongo["kurse"].delete_many({})

        # Benutzer + Rollen
        cursor.execute("SELECT * FROM Benutzer")
        users = cursor.fetchall()

        for user in users:
            user_id = user["UserID"]

            cursor.execute("SELECT * FROM Student WHERE StudentenID = %s", (user_id,))
            student = cursor.fetchone()

            cursor.execute("SELECT * FROM Lehrer WHERE LehrerID = %s", (user_id,))
            lehrer = cursor.fetchone()

            role = None
            extra = {}

            if student:
                role = "student"
                extra = {
                    "studentenID": student["StudentenID"],
                    "studienstatus": student["Studienstatus"],
                    "einschreibedatum": str(student["Einschreibedatum"])
                }

            if lehrer:
                role = "teacher"
                extra = {
                    "lehrerID": lehrer["LehrerID"],
                    "fachgebiet": lehrer["Fachgebiet"],
                    "qualifikation": lehrer["Qualifikation"]
                }

            mongo["users"].insert_one({
                "userID": user["UserID"],
                "name": user["Name"],
                "alter": user["Alter"],
                "email": user["EMail"],
                "passwort": user["Passwort"],
                "role": role,
                "details": extra,
                "managedCourses": []
            })

        # Kurse mit Lektionen, Ressourcen, Anmeldungen, Voraussetzungen, Lehrer
        cursor.execute("SELECT * FROM Kurs")
        courses = cursor.fetchall()

        for course in courses:
            kurs_id = course["KursID"]

            cursor.execute("SELECT * FROM Lektion WHERE KursID = %s", (kurs_id,))
            lessons = cursor.fetchall()

            lesson_docs = []
            for lesson in lessons:
                cursor.execute(
                    """
                    SELECT * FROM Ressource
                    WHERE KursID = %s AND LektionNummer = %s
                    """,
                    (kurs_id, lesson["LektionNummer"])
                )
                resources = cursor.fetchall()

                lesson_docs.append({
                    "lektionNummer": lesson["LektionNummer"],
                    "titel": lesson["Titel"],
                    "ressourcen": [
                        {
                            "ressourcenID": r["RessourcenID"],
                            "dateiname": r["Dateiname"],
                            "dateityp": r["Dateityp"],
                            "uploaddatum": str(r["Uploaddatum"]),
                            "dateigroesse": r["Dateigroesse"]
                        }
                        for r in resources
                    ]
                })

            cursor.execute("SELECT StudentenID FROM meldetsichan WHERE KursID = %s", (kurs_id,))
            registrations = cursor.fetchall()

            cursor.execute("SELECT VoraussetzungKursID FROM setztvoraus WHERE KursID = %s", (kurs_id,))
            prerequisites = cursor.fetchall()

            cursor.execute("SELECT LehrerID FROM verwaltet WHERE KursID = %s", (kurs_id,))
            teachers = cursor.fetchall()

            mongo["kurse"].insert_one({
                "kursID": kurs_id,
                "titel": course["Titel"],
                "kategorie": course["Kategorie"],
                "lektionen": lesson_docs,
                "angemeldeteStudenten": [
                    r["StudentenID"] for r in registrations
                ],
                "voraussetzungen": [
                    p["VoraussetzungKursID"] for p in prerequisites
                ],
                "verwaltetVon": [
                    t["LehrerID"] for t in teachers
                ]
            })

        # Fill managedCourses for teacher users
        all_courses = list(mongo["kurse"].find({}))

        for course in all_courses:
            for teacher_id in course.get("verwaltetVon", []):
                mongo["users"].update_one(
                    {"userID": teacher_id, "role": "teacher"},
                    {"$addToSet": {"managedCourses": course["_id"]}}
                )

        cursor.close()
        sql.close()

        return jsonify({
            "success": True,
            "message": "Migration to MongoDB finished successfully."
        })

    except Exception as e:
        return jsonify({
            "success": False,
            "message": str(e)
        }), 500


# ══════════════════════════════════════════════════════════════════════
# MURAD – UC1 Kursanmeldung
# ══════════════════════════════════════════════════════════════════════

# Helper for dropdowns
@app.route('/api/sql/enrol-data')
def enrol_data():
    db = get_sql()
    cursor = db.cursor(dictionary=True)

    cursor.execute("""
        SELECT s.StudentenID, b.Name
        FROM Student s
        JOIN Benutzer b ON s.StudentenID = b.UserID
        ORDER BY b.Name
    """)
    students = cursor.fetchall()

    cursor.execute("SELECT KursID, Titel FROM Kurs ORDER BY Titel")
    courses = cursor.fetchall()

    cursor.close()
    db.close()

    return jsonify({
        "students": students,
        "courses": courses
    })


@app.route('/api/sql/enrol', methods=['POST'])
def enrol():
    data = request.get_json()

    studentenID = int(data['studentenID'])
    kursID = int(data['kursID'])

    db = get_sql()
    cursor = db.cursor()

    cursor.execute(
        "SELECT * FROM meldetsichan WHERE StudentenID = %s AND KursID = %s",
        (studentenID, kursID)
    )

    if cursor.fetchone():
        cursor.close()
        db.close()
        return jsonify({
            "success": False,
            "message": "Student ist bereits für diesen Kurs angemeldet."
        }), 400

    cursor.execute(
        "INSERT INTO meldetsichan (StudentenID, KursID) VALUES (%s, %s)",
        (studentenID, kursID)
    )

    db.commit()
    cursor.close()
    db.close()

    return jsonify({
        "success": True,
        "message": "Student wurde erfolgreich angemeldet."
    })


@app.route('/api/sql/report1')
def report1():
    db = get_sql()
    cursor = db.cursor(dictionary=True)

    cursor.execute("""
        SELECT
            k.KursID,
            k.Titel,
            COUNT(m.StudentenID) AS Anzahl_Studenten
        FROM Kurs k
        LEFT JOIN meldetsichan m ON k.KursID = m.KursID
        GROUP BY k.KursID, k.Titel
        ORDER BY k.Titel
    """)

    result = cursor.fetchall()
    cursor.close()
    db.close()

    return jsonify(result)


# MongoDB helper for Murad dropdowns
@app.route('/api/mongo/enrol-data')
def mongo_enrol_data():
    db = get_mongo()

    students = list(db.users.find(
        {"role": "student"},
        {"_id": 0, "userID": 1, "name": 1}
    ))

    courses = list(db.kurse.find(
        {},
        {"_id": 0, "kursID": 1, "titel": 1}
    ))

    return jsonify({
        "students": students,
        "courses": courses
    })


@app.route('/api/mongo/enrol', methods=['POST'])
def mongo_enrol():
    data = request.get_json()

    studentenID = int(data['studentenID'])
    kursID = int(data['kursID'])

    db = get_mongo()

    course = db.kurse.find_one({"kursID": kursID})

    if not course:
        return jsonify({
            "success": False,
            "message": "Kurs wurde nicht gefunden."
        }), 404

    if studentenID in course.get("angemeldeteStudenten", []):
        return jsonify({
            "success": False,
            "message": "Student ist bereits für diesen Kurs angemeldet."
        }), 400

    db.kurse.update_one(
        {"kursID": kursID},
        {"$addToSet": {"angemeldeteStudenten": studentenID}}
    )

    return jsonify({
        "success": True,
        "message": "MongoDB: Student wurde erfolgreich angemeldet."
    })


@app.route('/api/mongo/report1')
def mongo_report1():
    db = get_mongo()

    result = list(db.kurse.aggregate([
        {
            "$project": {
                "_id": 0,
                "KursID": "$kursID",
                "Titel": "$titel",
                "Anzahl_Studenten": {
                    "$size": {
                        "$ifNull": ["$angemeldeteStudenten", []]
                    }
                }
            }
        },
        {"$sort": {"Titel": 1}}
    ]))

    return jsonify(result)


# ══════════════════════════════════════════════════════════════════════
# DMYTRO – UC2 Lektion hinzufügen
# ══════════════════════════════════════════════════════════════════════
@app.route('/api/sql/lesson-courses')
def lesson_courses():
    db = get_sql()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT KursID, Titel, Kategorie FROM Kurs ORDER BY Titel")
    result = cursor.fetchall()
    cursor.close()
    db.close()
    return jsonify(result)


# SQL: DMYTRO – add lesson with resource
@app.route('/api/sql/add-lesson', methods=['POST'])
def add_lesson():
    data = request.get_json()

    kursID = int(data['kursID'])
    lektionNummer = int(data['lektionNummer'])
    lektionTitel = data['lektionTitel']
    dateiname = data['dateiname']
    dateityp = data['dateityp']
    dateigroesse = int(data['dateigroesse'])

    db = get_sql()
    cursor = db.cursor()

    cursor.execute(
        "INSERT INTO Lektion (LektionNummer, Titel, KursID) VALUES (%s, %s, %s)",
        (lektionNummer, lektionTitel, kursID)
    )

    cursor.execute("SELECT COALESCE(MAX(RessourcenID), 400) + 1 FROM Ressource")
    next_resource_id = cursor.fetchone()[0]

    cursor.execute(
        """
        INSERT INTO Ressource
        (RessourcenID, Dateiname, Dateityp, Uploaddatum, Dateigroesse, LektionNummer, KursID)
        VALUES (%s, %s, %s, CURDATE(), %s, %s, %s)
        """,
        (next_resource_id, dateiname, dateityp, dateigroesse, lektionNummer, kursID)
    )

    db.commit()
    cursor.close()
    db.close()

    return jsonify({
        "success": True,
        "message": "Lektion mit Ressource wurde hinzugefügt.",
        "ressourcenID": next_resource_id
    })


# SQL: DMYTRO – report total resources per course
@app.route('/api/sql/report2')
def report2():
    db = get_sql()
    cursor = db.cursor(dictionary=True)

    cursor.execute(
        """
        SELECT
            k.KursID,
            k.Titel,
            COUNT(r.RessourcenID) AS Anzahl_Ressourcen
        FROM Kurs k
        LEFT JOIN Lektion l ON k.KursID = l.KursID
        LEFT JOIN Ressource r
            ON l.KursID = r.KursID
           AND l.LektionNummer = r.LektionNummer
        GROUP BY k.KursID, k.Titel
        ORDER BY k.Titel
        """
    )

    result = cursor.fetchall()
    cursor.close()
    db.close()
    return jsonify(result)


# MongoDB helper: courses for Dmytro dropdown
@app.route('/api/mongo/lesson-courses')
def mongo_lesson_courses():
    db = get_mongo()
    result = list(db.kurse.find(
        {},
        {"_id": 0, "kursID": 1, "titel": 1, "kategorie": 1}
    ))
    return jsonify(result)


# MongoDB: DMYTRO – add lesson with resource
@app.route('/api/mongo/add-lesson', methods=['POST'])
def mongo_add_lesson():
    data = request.get_json()

    kursID = int(data['kursID'])
    lektionNummer = int(data['lektionNummer'])
    lektionTitel = data['lektionTitel']
    dateiname = data['dateiname']
    dateityp = data['dateityp']
    dateigroesse = int(data['dateigroesse'])

    db = get_mongo()

    last_resource = list(db.kurse.aggregate([
        {"$unwind": "$lektionen"},
        {"$unwind": "$lektionen.ressourcen"},
        {"$sort": {"lektionen.ressourcen.ressourcenID": -1}},
        {"$limit": 1},
        {"$project": {"_id": 0, "ressourcenID": "$lektionen.ressourcen.ressourcenID"}}
    ]))

    next_resource_id = last_resource[0]["ressourcenID"] + 1 if last_resource else 401

    new_lesson = {
        "lektionNummer": lektionNummer,
        "titel": lektionTitel,
        "ressourcen": [
            {
                "ressourcenID": next_resource_id,
                "dateiname": dateiname,
                "dateityp": dateityp,
                "uploaddatum": "2026-03-10",
                "dateigroesse": dateigroesse
            }
        ]
    }

    db.kurse.update_one(
        {"kursID": kursID},
        {"$push": {"lektionen": new_lesson}}
    )

    return jsonify({
        "success": True,
        "message": "MongoDB: Lektion mit Ressource wurde hinzugefügt.",
        "ressourcenID": next_resource_id
    })


# MongoDB: DMYTRO – report total resources per course
@app.route('/api/mongo/report2')
def mongo_report2():
    db = get_mongo()

    result = list(db.kurse.aggregate([
        {
            "$project": {
                "_id": 0,
                "KursID": "$kursID",
                "Titel": "$titel",
                "Anzahl_Ressourcen": {
                    "$sum": {
                        "$map": {
                            "input": "$lektionen",
                            "as": "l",
                            "in": {"$size": "$$l.ressourcen"}
                        }
                    }
                }
            }
        },
        {"$sort": {"Titel": 1}}
    ]))

    return jsonify(result)


# ══════════════════════════════════════════════════════════════════════
# SINA – UC3 Kurs verwalten
# ══════════════════════════════════════════════════════════════════════

@app.route('/api/sql/teachers')
def get_teachers():
    db = get_sql()
    cursor = db.cursor(dictionary=True)
    cursor.execute('''
        SELECT l.LehrerID, b.Name
        FROM Lehrer l
        JOIN Benutzer b ON l.LehrerID = b.UserID
        ORDER BY b.Name
    ''')
    result = cursor.fetchall()
    cursor.close()
    db.close()
    return jsonify(result)
 
 
@app.route('/api/sql/courses')
def get_courses():
    db = get_sql()
    cursor = db.cursor(dictionary=True)
    cursor.execute('SELECT KursID, Titel, Kategorie FROM Kurs ORDER BY Titel')
    result = cursor.fetchall()
    cursor.close()
    db.close()
    return jsonify(result)
 
 
@app.route('/api/sql/create-course', methods=['POST'])
def create_course():
    data      = request.get_json()
    titel     = data['titel']
    kategorie = data['kategorie']
    lehrerID  = int(data['lehrerID'])
 
    db = get_sql()
    cursor = db.cursor()
 
    # get next KursID
    cursor.execute('SELECT COALESCE(MAX(KursID), 0) + 1 FROM Kurs')
    next_id = cursor.fetchone()[0]
 
    # insert new course
    cursor.execute(
        'INSERT INTO Kurs (KursID, Titel, Kategorie) VALUES (%s, %s, %s)',
        (next_id, titel, kategorie)
    )
 
    # assign teacher to course
    cursor.execute(
        'INSERT INTO verwaltet (LehrerID, KursID) VALUES (%s, %s)',
        (lehrerID, next_id)
    )
 
    db.commit()
    cursor.close()
    db.close()
    return jsonify({'success': True, 'kursID': next_id})
 
 
@app.route('/api/sql/edit-course', methods=['POST'])
def edit_course():
    data      = request.get_json()
    kursID    = int(data['kursID'])
    titel     = data['titel']
    kategorie = data['kategorie']
 
    db = get_sql()
    cursor = db.cursor()
    cursor.execute(
        'UPDATE Kurs SET Titel=%s, Kategorie=%s WHERE KursID=%s',
        (titel, kategorie, kursID)
    )
    db.commit()
    cursor.close()
    db.close()
    return jsonify({'success': True})
 
 
@app.route('/api/sql/report3')
def report3():
    db = get_sql()
    cursor = db.cursor(dictionary=True)
    cursor.execute('''
        SELECT b.UserID, b.Name, l.LehrerID, k.Kategorie,
               COUNT(k.KursID) AS Anzahl_Kurse
        FROM Benutzer b
        JOIN Lehrer l    ON b.UserID   = l.LehrerID
        JOIN verwaltet v ON l.LehrerID = v.LehrerID
        JOIN Kurs k      ON v.KursID   = k.KursID
        WHERE k.Kategorie = 'Datenbank System'
        GROUP BY b.UserID, b.Name, l.LehrerID, k.Kategorie
    ''')
    result = cursor.fetchall()
    cursor.close()
    db.close()
    return jsonify(result)

# MongoDB
 
@app.route('/api/mongo/teachers')
def mongo_get_teachers():
    db = get_mongo()
    result = list(db.users.find(
        {'role': 'teacher'},
        {'_id': 0, 'userID': 1, 'name': 1}
    ))
    return jsonify(result)
 
 
@app.route('/api/mongo/courses')
def mongo_get_courses():
    db = get_mongo()
    result = list(db.kurse.find(
        {},
        {'_id': 0, 'kursID': 1, 'titel': 1, 'kategorie': 1}
    ))
    return jsonify(result)
 
 
@app.route('/api/mongo/create-course', methods=['POST'])
def mongo_create_course():
    data      = request.get_json()
    titel     = data['titel']
    kategorie = data['kategorie']
    lehrerID  = int(data['lehrerID'])
 
    db = get_mongo()
 
    # get next kursID
    last    = db.kurse.find_one(sort=[('kursID', -1)])
    next_id = (last['kursID'] + 1) if last else 1
 
    # insert course
    result = db.kurse.insert_one({
        'kursID'   : next_id,
        'titel'    : titel,
        'kategorie': kategorie,
        'lektionen': []
    })
 
    # assign teacher
    db.users.update_one(
        {'userID': lehrerID, 'role': 'teacher'},
        {'$addToSet': {'managedCourses': result.inserted_id}}
    )
 
    return jsonify({'success': True, 'kursID': next_id})
 
 
@app.route('/api/mongo/edit-course', methods=['POST'])
def mongo_edit_course():
    data      = request.get_json()
    kursID    = int(data['kursID'])
    titel     = data['titel']
    kategorie = data['kategorie']
 
    db = get_mongo()
    db.kurse.update_one(
        {'kursID': kursID},
        {'$set': {'titel': titel, 'kategorie': kategorie}}
    )
    return jsonify({'success': True})
 
 
@app.route('/api/mongo/report3')
def mongo_report3():
    db = get_mongo()
    result = list(db.users.aggregate([
        {'$match' : {'role': 'teacher'}},
        {'$unwind': '$managedCourses'},
        {'$lookup': {
            'from'        : 'kurse',
            'localField'  : 'managedCourses',
            'foreignField': '_id',
            'as'          : 'kurs'
        }},
        {'$unwind': '$kurs'},
        {'$match' : {'kurs.kategorie': 'Datenbank System'}},
        {'$group' : {
            '_id'         : {'userID': '$userID', 'name': '$name'},
            'Anzahl_Kurse': {'$sum': 1}
        }},
        {'$project': {
            '_id'         : 0,
            'UserID'      : '$_id.userID',
            'Name'        : '$_id.name',
            'Anzahl_Kurse': 1
        }}
    ]))
    return jsonify(result)

# ══════════════════════════════════════════════════════════════════════
# Serve frontend
# ══════════════════════════════════════════════════════════════════════

@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def serve(path):
    return send_from_directory(app.static_folder, 'index.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000, debug=True)