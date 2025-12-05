# **FastAPI Role-Based Access Control (RBAC) Backend**

A production-ready **FastAPI backend** implementing **role hierarchy (L1 → L2 → L3)** with secure authentication (JWT), PostgreSQL, bcrypt password hashing, and RBAC-protected data access.

---

# **Features**

### Authentication

* JWT-based login (`/auth/login`)
* Secure password hashing using **bcrypt**

### Role Hierarchy

| Role   | Level | Permissions                     |
| ------ | ----- | ------------------------------- |
| **L1** | 1     | Full access to all users & data |
| **L2** | 2     | Can manage L3 only              |
| **L3** | 3     | No management permissions       |

### User Management

* Create user (L1 → L2/L3, L2 → L3)
* Reset password
* Update username
* Delete user
* List all users (L1 only)

### Data Access Example

Two sample business tables:

| Table        | L1 | L2 | L3 |
| ------------ | -- | -- | -- |
| **products** | ✔  | ✔  | ❌  |
| **orders**   | ✔  | ❌  | ❌  |

---

#  **Project Structure**

```
fastapi-role-backend/
│
├── app/
│   ├── main.py
│   ├── auth.py
│   ├── crud.py
│   ├── database.py
│   ├── models.py
│   ├── permissions.py
│   ├── rbac.py
│   ├── schemas.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

# 🛠 **Tech Stack**

* **FastAPI** – API framework
* **SQLAlchemy** – ORM
* **PostgreSQL** – Database
* **bcrypt** – Password hashing
* **Python-JOSE** – JWT Authentication
* **Uvicorn** – ASGI server

---

# **Installation**

### 1️⃣ Clone the repository

```bash
git clone https://github.com/<your-username>/fastapi-role-backend.git
cd fastapi-role-backend
```

### 2️⃣ Create virtual environment

```bash
python -m venv venv
.\venv\Scripts\activate
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Configure database

Update your PostgreSQL connection in `app/database.py`:

```python
DATABASE_URL = "postgresql://postgres:<password>@localhost:5432/rolesdb"
```

### 5️⃣ Create tables

Tables auto-create on first startup via:

```python
Base.metadata.create_all(bind=engine)
```

---

# ▶️ **Run Server**

```bash
uvicorn app.main:app --reload
```

Open Swagger UI:

```
http://127.0.0.1:8000/docs
```

---
