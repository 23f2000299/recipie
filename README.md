#  Recipe API – Flask Backend

##  About The Project

This is a RESTful Recipe API built using Flask and SQLAlchemy.

The API allows users to:
- Retrieve recipe data from a SQLite database
- Apply dynamic numeric filtering (`>`, `>=`, `<`, `<=`, `=`)
- Use offset-based pagination (`page`, `limit`)
- Load recipe data from a JSON file
- Follow a modular backend architecture

This project demonstrates backend fundamentals such as:
- Query building
- Pagination logic
- Dynamic filtering
- Database modeling
- Clean project structure

---

##  Tech Stack

- Backend Framework: Flask
- ORM: SQLAlchemy
- Database: SQLite
- Language: Python
- Version Control: Git & GitHub

---

## 📂 Project Structure
<img width="245" height="408" alt="image" src="https://github.com/user-attachments/assets/832e8a26-0356-4855-af1e-90deb20e3b0d" />

## 📁 Structure Explanation

### controllers/

- `config.py` → Application configuration
- `database.py` → Database initialization
- `models.py` → SQLAlchemy model definitions
- `routes.py` → API endpoints, filtering logic, pagination logic

### json_loader.py

- Reads data from `recipes.json`
- Inserts records into database
- Handles commit and rollback

### main.py

- Creates Flask application
- Initializes database
- Registers routes
- Runs development server

---

# 📡 API Endpoints

## 🔹 GET /recipes

Fetch recipes with optional filtering and pagination.

---
##Output
<img width="1912" height="944" alt="image" src="https://github.com/user-attachments/assets/e92a9ec5-0ae6-4069-99b5-dc93b8cff956" />
<img width="1883" height="694" alt="image" src="https://github.com/user-attachments/assets/38397616-08e3-4169-8236-be7f88560d36" />

