# 🎓 Lernplattform

**A side-by-side SQL vs. NoSQL learning platform** — the same three use cases implemented
once against MariaDB and once against MongoDB, so you can compare relational and
document-based modeling on identical data.

> Group 12 · ISE 2026S · Milestone 2

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.0-000000?logo=flask&logoColor=white)
![MariaDB](https://img.shields.io/badge/MariaDB-11-003545?logo=mariadb&logoColor=white)
![MongoDB](https://img.shields.io/badge/MongoDB-7-47A248?logo=mongodb&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker&logoColor=white)

---

## Overview

Lernplattform is a small course-management app built for a database systems course. Every
feature is implemented **twice** — once with SQL queries against MariaDB, once with
aggregation pipelines against MongoDB — and the UI lets you flip between the two backends
per feature to compare behavior, query shape, and data modeling side by side.

## Features

| #   | Use case                                   | Description                                                                                    |
| --- | ------------------------------------------ | ---------------------------------------------------------------------------------------------- |
| UC1 | **Kursanmeldung** (Course Enrollment)      | Enroll a student in a course; report of student count per course                               |
| UC2 | **Lektion hinzufügen** (Lesson Management) | Add a lesson with an attached resource to a course; report of resource count per course        |
| UC3 | **Kursverwaltung** (Course Administration) | Create/edit courses and assign a teacher; report of courses per teacher (filtered by category) |

Plus two utility endpoints that seed and cross-populate both databases:

- **Generate Data** — wipes and repopulates MariaDB with randomized students, teachers,
  courses, lessons and resources.
- **Migrate to MongoDB** — reads the current MariaDB state and rebuilds the equivalent
  denormalized documents in MongoDB.

## Architecture

```
┌────────────────────────┐
│   Browser (index.html) │
└───────────┬─────────────┘
            │ fetch() → /api/...
┌───────────▼─────────────┐
│  Flask backend (app.py) │
│  served via gunicorn    │
└──────┬─────────────┬────┘
       │             │
┌──────▼──────┐ ┌────▼────────┐
│  MariaDB    │ │  MongoDB    │
│  (relational)│ │ (documents) │
└─────────────┘ └─────────────┘
```

All three services run as Docker containers on a shared bridge network. Only the webapp
(port `3000`) is published to the host — the databases are reachable exclusively from
inside the Docker network.

## Tech stack

| Layer         | Technology                                       |
| ------------- | ------------------------------------------------ |
| Frontend      | Static HTML5 + CSS3 + vanilla JS (no build step) |
| Backend       | Python 3.12, Flask, served by Gunicorn           |
| Relational DB | MariaDB 11                                       |
| Document DB   | MongoDB 7                                        |
| Orchestration | Docker Compose                                   |

## Getting started

### Prerequisites

- Docker + Docker Compose

### Run it

```bash
git clone <repository-url>
cd sql_nosql
docker compose up --build
```

Open **http://localhost:3000**.

On first launch the databases are empty — click **⚡ Generate Data** in the _Testdaten &
Migration_ section to seed MariaDB, then **🔄 Migrate to MongoDB** to copy that data into
Mongo so both modes have something to show.

### Stop

```bash
docker compose down
```

Add `-v` to also drop the database volumes and start from a clean slate.

## Project structure

```
sql_nosql/
├── docker-compose.yml       # 3-service orchestration (mariadb, mongodb, webapp)
├── backend/
│   ├── app.py                # Flask app: all API routes + static file serving
│   ├── requirements.txt
│   └── Dockerfile
├── db/
│   ├── Dockerfile             # MariaDB image + schema init
│   └── init/01_schema.sql     # DDL, run automatically on first container start
└── frontend/
    ├── index.html             # Single-page UI for all three use cases
    └── style.css              # Design system (cards, forms, tables, dark mode)
```

## Data model

### ER diagram

![ER diagram of the relational schema](docs/er-diagram.jpeg)

Chen-notation entity-relationship model for the MariaDB schema in `db/init/01_schema.sql`.
`Lehrer` and `Student` are both an `IS-A` specialization of `Benutzer`; `Kurs` relates to
itself through `setzt voraus` (prerequisites) and to `Student` both directly (`meldet sich
an`, enrollment) and indirectly via `Zeugnis` (completion record, `für` + `bekommen`).

### Tables & collections

Ten relational tables in MariaDB (`db/init/01_schema.sql`), mirrored in MongoDB as two
denormalized collections after migration:

| MariaDB table        | Purpose                                          |
| -------------------- | ------------------------------------------------ |
| `Benutzer`           | Base user record (shared by students & teachers) |
| `Student` / `Lehrer` | Role-specific extension of `Benutzer`            |
| `Kurs`               | Course                                           |
| `Lektion`            | Lesson within a course                           |
| `Ressource`          | File/material attached to a lesson               |
| `meldetsichan`       | Student ↔ course enrollment                      |
| `verwaltet`          | Teacher ↔ course assignment                      |
| `setztvoraus`        | Course prerequisites (course ↔ course)           |
| `Zeugnis`            | Course completion record                         |

| MongoDB collection | Shape                                                                                                                                                         |
| ------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `users`            | One document per user, with an embedded `details` object (student or teacher fields) and, for teachers, a `managedCourses` array                              |
| `kurse`            | One document per course, with embedded `lektionen` (each holding its own `ressourcen`), plus `angemeldeteStudenten`, `voraussetzungen`, `verwaltetVon` arrays |

## API reference

All endpoints are duplicated under `/api/sql/*` and `/api/mongo/*` with matching request/response
shapes, except the two seed/migration endpoints which only make sense once.

| Method | Endpoint                           | Description                                                 |
| ------ | ---------------------------------- | ----------------------------------------------------------- |
| POST   | `/api/generate`                    | Wipe and reseed MariaDB with random test data               |
| POST   | `/api/migrate`                     | Copy current MariaDB state into MongoDB                     |
| GET    | `/api/{sql\|mongo}/enrol-data`     | Students + courses for the enrollment dropdowns             |
| POST   | `/api/{sql\|mongo}/enrol`          | Enroll a student in a course                                |
| GET    | `/api/{sql\|mongo}/report1`        | Report: students per course                                 |
| GET    | `/api/{sql\|mongo}/lesson-courses` | Courses for the "add lesson" dropdown                       |
| POST   | `/api/{sql\|mongo}/add-lesson`     | Add a lesson + resource to a course                         |
| GET    | `/api/{sql\|mongo}/report2`        | Report: resources per course                                |
| GET    | `/api/{sql\|mongo}/teachers`       | Teachers for the course-admin dropdowns                     |
| GET    | `/api/{sql\|mongo}/courses`        | All courses                                                 |
| POST   | `/api/{sql\|mongo}/create-course`  | Create a course and assign a teacher                        |
| POST   | `/api/{sql\|mongo}/edit-course`    | Update a course's title/category                            |
| GET    | `/api/{sql\|mongo}/report3`        | Report: courses per teacher (category = "Datenbank System") |

## Configuration

Connection settings are passed as environment variables in `docker-compose.yml` (see
`.env.example` for the full list and their defaults):

| Variable                                              | Used by         | Default                                                                      |
| ----------------------------------------------------- | --------------- | ---------------------------------------------------------------------------- |
| `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASS` | Flask → MariaDB | `mariadb`, `3306`, `lernplattform`, `appuser`, `apppass`                     |
| `MONGO_URI`                                           | Flask → MongoDB | `mongodb://mongouser:mongopass@mongodb:27017/lernplattform?authSource=admin` |

> ⚠️ These are demo credentials for local development only — rotate them before deploying
> anywhere reachable outside your machine.

## Team

| Member | Use case                 |
| ------ | ------------------------ |
| Murad  | UC1 — Kursanmeldung      |
| Dmytro | UC2 — Lektion hinzufügen |
| Sina   | UC3 — Kursverwaltung     |
