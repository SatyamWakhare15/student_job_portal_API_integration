# 🚀 Student Career Portal API

A specialized backend API built with **Django** and **Django REST Framework (DRF)** designed to help students discover and apply for jobs. This project features a custom user authentication system using **JWT (JSON Web Tokens)** for secure access.

---

## ✨ Key Features
- **Custom Student Model**: Replaced Django's default username-based login with an **Email & Mobile Number** system.
- **JWT Authentication**: Secure endpoints using `rest_framework_simplejwt`.
- **Job Listings**: API endpoints for students to browse and retrieve job opportunities.
- **Clean API Design**: Structured endpoints for registration, login, and data retrieval.

## 🛠️ Tech Stack
- **Backend**: Django 6.x, Django REST Framework
- **Auth**: SimpleJWT
- **Database**: SQLite (Development)

---

## 🚀 Getting Started

### 1. Installation
Clone the repository and install dependencies:
```bash
pip install django djangorestframework djangorestframework-simplejwt
```

### 2. Database Setup
```bash
python manage.py makemigrations students
python manage.py migrate
```

### 3. Run the Server
```bash
python manage.py runserver
```

---

## 📡 API Endpoints

| Endpoint | Method | Description | Auth Required |
| :--- | :--- | :--- | :--- |
| `/register/` | `POST` | Create a new student account | No |
| `/login/` | `POST` | Get JWT access & refresh tokens | No |
| `/jobs/` | `GET` | List all available job opportunities | **Yes (JWT)** |
| `/admin/` | `GET` | Django Administration Panel | **Yes (Staff)** |

---

## 📸 Project Summary
This project demonstrates professional Django skills including:
- Overriding the `AbstractBaseUser` and `BaseUserManager`.
- Implementing Class-Based Views (CBV).
- Configuring secure API permissions and Token-based security.
