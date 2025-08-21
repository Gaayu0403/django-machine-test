# 📌 Django REST API – Clients, Projects & Users

This project is a **Machine Test** built with **Django REST Framework** and **MySQL**.  
It implements a system to manage **Clients, Projects, and Users** with proper REST APIs.

---

## 🔥 What This Project Does
- ✅ **User Authentication** using JWT (login / token refresh)
- ✅ **Client Management**
  - Create / View / Update / Delete clients
- ✅ **Project Management**
  - Create projects under a client
  - Assign multiple users to a project
- ✅ **User-Based Access**
  - Logged-in users can view only their assigned projects
- ✅ **Relational Data**
  - One client → many projects  
  - One project → many users

---

## 🛠 Tech Stack
- **Python** 3.10+
- **Django** 4.x
- **Django REST Framework**
- **MySQL**
- **SimpleJWT** (for authentication)

---

## ⚡ Setup Instructions

1. **Clone repository**
   ```bash
   git clone https://github.com/<your-username>/django-machine-test.git
   cd django-machine-test
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate      # Linux / macOS
   venv\Scripts\activate         # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure database**  
   Update `.env` or `settings.py` with MySQL credentials:
   ```env
   DB_NAME=machine_test
   DB_USER=root
   DB_PASSWORD=yourpassword
   DB_HOST=127.0.0.1
   DB_PORT=3306
   ```

5. **Run migrations**
   ```bash
   python manage.py migrate
   ```

6. **Create superuser**
   ```bash
   python manage.py createsuperuser
   ```

7. **Run development server**
   ```bash
   python manage.py runserver
   ```

---

## 🔑 Authentication
This project uses **JWT Authentication**.

- **Get Token**
  ```http
  POST /api/token/
  {
    "username": "your_username",
    "password": "your_password"
  }
  ```

- **Refresh Token**
  ```http
  POST /api/token/refresh/
  ```

Use the token in headers:
```
Authorization: Bearer <access_token>
```

---

## 📚 API Endpoints

### 🔹 Clients
| Method | Endpoint          | Description             |
|--------|------------------|-------------------------|
| GET    | `/api/clients/`   | List all clients        |
| POST   | `/api/clients/`   | Create a new client     |
| GET    | `/api/clients/{id}/` | Retrieve client + projects |
| PUT    | `/api/clients/{id}/` | Update client info      |
| DELETE | `/api/clients/{id}/` | Delete client           |

---

### 🔹 Projects
| Method | Endpoint                    | Description                       |
|--------|-----------------------------|-----------------------------------|
| POST   | `/api/clients/{id}/projects/` | Create project for a client + assign users |
| GET    | `/api/projects/`             | List projects of logged-in user   |

---

## 🗂 Example Requests & Responses

### ➤ Create Client
**POST** `/api/clients/`
```json
{
  "client_name": "Company A"
}
```

**Response**
```json
{
  "id": 3,
  "client_name": "Company A",
  "created_by": "Rohit",
  "created_at": "2025-08-21T11:03:55Z"
}
```

---

### ➤ Create Project for Client
**POST** `/api/clients/1/projects/`
```json
{
  "project_name": "Project Alpha",
  "users": [1, 2]
}
```

**Response**
```json
{
  "id": 5,
  "project_name": "Project Alpha",
  "client": "Company A",
  "users": [
    {"id": 1, "name": "Rohit"},
    {"id": 2, "name": "Anita"}
  ],
  "created_by": "Admin",
  "created_at": "2025-08-21T11:03:55Z"
}
```

---

### ➤ Get Projects for Logged-in User
**GET** `/api/projects/`
```json
[
  {
    "id": 1,
    "project_name": "Project Alpha",
    "client": "Company A",
    "created_by": "Admin",
    "created_at": "2025-08-21T11:03:55Z"
  }
]
```

---

## 👤 Users
- Uses Django’s built-in `User` model
- Manage users from **Django Admin** (`/admin/`)  
- Assign users to projects via API

---

## ✅ Key Points for Interview
- Designed a **REST API system** with proper relations between **Users, Clients, Projects**
- Implemented **CRUD operations** for clients and projects
- Added **JWT Authentication** for secure access
- Ensured **User-based access control** (users only see their projects)
- Used **MySQL** as relational DB

---

## 📄 License
This project is built for **machine test / learning purposes**.
