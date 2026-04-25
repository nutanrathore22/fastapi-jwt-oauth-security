# 🚀 FastAPI Secure API Project

## 📌 Project Overview

This project is a RESTful API built using FastAPI that demonstrates secure API development using multiple authentication mechanisms. It includes three core resources: Users, Products, and Orders, each secured using different authentication strategies.

The application is designed to follow REST API best practices, proper request validation, and database integration using SQLAlchemy and SQLite.

---

## ⚙️ Tech Stack

* Python 3.x
* FastAPI
* SQLAlchemy
* SQLite
* Pydantic
* JWT (JSON Web Tokens)
* OAuth2 (Bearer Token)
* API Key Authentication

---

## 🔐 Authentication & Security

| Resource | Security Method             |
| -------- | --------------------------- |
| Users    | JWT Authentication          |
| Products | Bearer Token (OAuth2 style) |
| Orders   | API Key                     |

---

## 📂 Project Structure

```
api_project/
│── app.py           # Main FastAPI application
│── models.py        # Database models
│── schemas.py       # Pydantic schemas
│── database.py      # Database configuration
│── test.db          # SQLite database
│── requirements.txt # Dependencies
│── README.md        # Project documentation
```

---

## 🚀 How to Run the Project

### 1️⃣ Clone the Repository

```bash
git clone <your-repo-link>
cd api_project
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Run Server

```bash
uvicorn app:app --reload
```

### 4️⃣ Open Swagger UI

👉 http://127.0.0.1:8000/docs

---

## 📌 API Endpoints

---

### 👤 Users API

#### ➤ Create User

**POST /users**

Request Body:

```json
{
  "name": "Nutan",
  "email": "nutan@gmail.com",
  "password": "1234"
}
```

---

#### ➤ Login (JWT Token)

**POST /login**

Request:

```json
{
  "email": "nutan@gmail.com",
  "password": "1234"
}
```

Response:

```json
{
  "access_token": "your_jwt_token"
}
```

---

### 📦 Products API (Protected with Token)

#### ➤ Create Product

**POST /products**

Headers:

```
Authorization: Bearer <token>
```

Body:

```json
{
  "name": "Laptop",
  "price": 50000
}
```

---

#### ➤ Get Products

**GET /products**

Headers:

```
Authorization: Bearer <token>
```

---

### 🛒 Orders API (Protected with API Key)

#### ➤ Create Order

**POST /orders**

Headers:

```
api-key: mysecretkey
```

Body:

```json
{
  "user_id": 1,
  "product_id": 1
}
```

---

#### ➤ Get Orders

**GET /orders**

Headers:

```
api-key: mysecretkey
```

---

## ✅ Features Implemented

* ✔ RESTful API design
* ✔ CRUD operations (Create + Read)
* ✔ Request validation using Pydantic
* ✔ JWT Authentication
* ✔ Bearer Token authorization
* ✔ API Key security
* ✔ SQLite database integration
* ✔ Auto-generated API documentation (Swagger UI)
* ✔ Clean and modular code structure

---

## ⚡ Optional Enhancements (Future Scope)

* Update & Delete APIs
* Pagination and filtering
* Async API implementation
* Role-based authentication
* Deployment on cloud (AWS/Render)

---

## 🧪 Testing

All APIs can be tested using:

* Swagger UI (built-in)
* Postman

---

## 👩‍💻 Author

**Nutan Rathore**

---

## 📢 Conclusion

This project demonstrates a complete FastAPI-based backend system with multiple authentication techniques, proper validation, and scalable architecture. It serves as a strong foundation for building production-ready APIs and microservices.
