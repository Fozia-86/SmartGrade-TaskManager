# 🚀 SmartGrade & Task Manager API

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-Framework-green)
![SQLModel](https://img.shields.io/badge/ORM-SQLModel-orange)
![Database](https://img.shields.io/badge/Database-SQLite-lightgrey)
![License](https://img.shields.io/badge/License-MIT-yellow)

A **RESTful Task Management API** built with **FastAPI** and **SQLModel**.
This project allows users to **create, view, complete, and delete tasks** using a simple API.

It is designed as a **beginner-friendly backend project** to demonstrate modern Python API development.

---

# 📌 Features

✅ Create tasks
✅ View all tasks
✅ Mark tasks as completed
✅ Delete tasks
✅ SQLite database integration
✅ Automatic database table creation
✅ Interactive API documentation

---

# 🧰 Tech Stack

| Technology   | Purpose                 |
| ------------ | ----------------------- |
| **FastAPI**  | API framework           |
| **SQLModel** | ORM for database models |
| **SQLite**   | Lightweight database    |
| **Uvicorn**  | ASGI server             |
| **Python**   | Programming language    |

---

# 📂 Project Structure

```
smartgrade-task-manager/
│
├── main.py          # Main FastAPI application
├── database.db      # SQLite database (auto created)
└── README.md        # Project documentation
```

---

# ⚙️ Installation & Setup

## 1️⃣ Clone Repository

```bash
git clone https://github.com/yourusername/smartgrade-task-manager.git
cd smartgrade-task-manager
```

---

## 2️⃣ Create Virtual Environment

```bash
python -m venv venv
```

Activate environment:

### Windows

```
venv\Scripts\activate
```

### Mac / Linux

```
source venv/bin/activate
```

---

## 3️⃣ Install Dependencies

```bash
pip install fastapi uvicorn sqlmodel
```

---

# ▶️ Run the Server

Start the API server using:

```bash
uvicorn main:app --reload
```

Server will run at:

```
http://127.0.0.1:8000
```

---

# 📚 API Documentation

FastAPI automatically provides interactive API documentation.

### Swagger UI

```
http://127.0.0.1:8000/docs
```

### ReDoc

```
http://127.0.0.1:8000/redoc
```

---

# 🔌 API Endpoints

## 🏠 Home

**GET /**

Response:

```json
{
  "message": "SmartGrade API is running smoothly!"
}
```

---

## ➕ Create Task

**POST /tasks/**

Example Request:

```json
{
  "title": "Complete FastAPI project",
  "description": "Finish the backend task manager",
  "priority": "High",
  "due_date": "2026-03-10"
}
```

---

## 📋 Get All Tasks

**GET /tasks/**

Returns a list of all tasks.

---

## ✅ Mark Task as Completed

**PATCH /tasks/{task_id}**

Example:

```
PATCH /tasks/1
```

---

## ❌ Delete Task

**DELETE /tasks/{task_id}**

Example:

```
DELETE /tasks/1
```

Response:

```json
{
  "status": "success",
  "message": "Task 1 deleted"
}
```

---

# 🗄 Database

This project uses **SQLite** as the database.

Database file:

```
database.db
```

Tables are automatically created when the application starts.

---

# 🔮 Future Improvements

* Task update endpoint
* Task filtering (priority, due date)
* Pagination
* User authentication (JWT)
* Frontend integration (React / Next.js)

---

# 👨‍💻 Author

**Your Name**

GitHub:
https://github.com/Fozia-86

---

---

## 🎥 Project Demo Video

Watch the full project demo here:

[SmartGrade Task Manager API Demo](https://youtu.be/gJXg3aoaBOI)


# ⭐ Support

If you found this project useful, consider **starring the repository** ⭐
