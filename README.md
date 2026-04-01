# FastAPI REST API with SQLite - CRUD Project

This project is a backend application built using **FastAPI** that implements RESTful APIs with full **CRUD (Create, Read, Update, Delete)** operations, integrated with a **SQLite database** for persistent data storage.
It demonstrates how to design, build, and manage a scalable API with proper database handling instead of relying on in-memory data.
---
## 🚀 Overview
This project focuses on building a real-world backend system where data is stored, retrieved, updated, and deleted using REST APIs.

It covers:
* API development using FastAPI
* Database integration using SQLite
* Data validation using Pydantic
* Clean project structure for scalability
---

## ⚙️ Features
* **Create**: Add new records to the database
* **Read**: Fetch all records or a specific record by ID
* **Update**: Modify existing database entries
* **Delete**: Remove records permanently
* SQLite database integration (lightweight and file-based)
* Automatic interactive API docs (`/docs`)
* Structured and modular codebase
---

## 🛠️ Tech Stack
* **Backend Framework**: FastAPI
* **Language**: Python
* **Database**: SQLite
* **Validation**: Pydantic
* **Server**: Uvicorn
---


## 📌 API Endpoints

| Method |     Description         |
| ------ | ----------------------  |
| GET    |  Retrieve all records   |
| GET    |  Retrieve single record |
| POST   |  Create new record      |
| PUT    |  Update record          |
| DELETE |  Delete record          |

---


1. Run server:

   ```
   uvicorn main:app --reload
   ```
2. Open API docs:

   ```
   http://127.0.0.1:8000/docs
   ```
---

## 🧠 What This Project Teaches

Most beginners build APIs without proper database handling. This project fixes that by:
* Separating database logic from routes
* Using schemas for validation instead of raw input
* Structuring code for maintainability
* Implementing real CRUD operations with persistence

---

## 📈 Future Improvements

* Add authentication (JWT-based login system)
* Replace SQLite with PostgreSQL for scalability
* Implement pagination and filtering
* Add error handling and logging
* Write unit and integration tests
---
## 📎 Conclusion

-This project demonstrates how to build a clean and functional backend system using FastAPI with SQLite, following REST principles and proper architecture.
-It is ideal for learning how real-world APIs interact with databases.
