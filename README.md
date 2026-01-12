# 📝 Todo Flask App

A user‑authenticated **Todo List web application** built with **Flask**, **SQLAlchemy**, and **Bootstrap**.
Users can sign up, log in securely, add tasks, and search through their personal todo list.

---

## 🚀 Features

* User Signup & Login
* Secure password hashing (Werkzeug)
* Session‑based authentication
* User‑specific tasks (data isolation)
* Add tasks with descriptions
* Search tasks by keyword
* Responsive UI with Bootstrap 5
* SQLite database (local development)

---

## 🛠 Tech Stack

* **Backend:** Flask (Python)
* **Database:** SQLite + SQLAlchemy ORM
* **Authentication:** Werkzeug security
* **Frontend:** HTML, Bootstrap 5
* **Version Control:** Git & GitHub

---

## 📂 Project Structure

```
TODO_LIST/
│
├── app.py
├── README.md
├── .gitignore
│
├── static/
│   └── images/
│       └── logo.png
│
├── templates/
│   ├── base.html
│   ├── index.html
│   └── auth/
│       ├── login.html
│       └── signup.html
│
└── instance/
    └── todo.db
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/todo-flask-app.git
cd todo-flask-app
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
```

Activate it:

* **Windows**

```bash
venv\Scripts\activate
```

* **Mac / Linux**

```bash
source venv/bin/activate
```

---

### 3️⃣ Install Dependencies

```bash
pip install flask flask-sqlalchemy
```

---

### 4️⃣ Run the Application

```bash
python app.py
```

Visit the app at:

```
http://127.0.0.1:5000/
```

---

## 🔐 Authentication Details

* Passwords are **hashed**, never stored in plain text
* Sessions maintain login state
* Each user can access **only their own tasks**

---

## 🧠 Learning Outcomes

* Flask routing & Jinja templating
* SQLAlchemy models & relationships
* Secure authentication flow
* Session handling
* CRUD operations
* Search functionality
* Git & GitHub workflow

---

## ⚠️ Notes

* SQLite is used for development simplicity
* `SECRET_KEY` is hardcoded for learning purposes
* Not production‑ready without environment variables & security hardening

---

## 📌 Future Improvements

* Flask‑Login integration
* Password reset via email
* Edit & delete tasks
* Pagination
* Deployment (Render / Railway)
* Environment‑based configuration

---

## 👩‍💻 Author

**Srushti Veer**
B.Tech CSE (AI & ML) Student
Aspiring Full‑Stack & AI Engineer

---

⭐ If you like this project, consider giving it a star on GitHub!
