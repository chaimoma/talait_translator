# TalAItTranslator Project

## Project Overview

TalAItTranslator is a full-stack translation web application that allows users to register, log in, and translate text securely using Hugging Face translation models. The backend is built with **FastAPI** and **PostgreSQL**, while the frontend is a simple, styled **HTML/CSS/JS** interface. Authentication is secured with **JWT tokens**, and protected routes prevent unauthorized access. The project is fully dockerized for easy deployment.

---

## Features

* **User Registration**: Create a new account with a username and password.
* **User Login**: Secure login with JWT token generation.
* **Protected Translation**: Only logged-in users can access the translation page.
* **Translation API**: Uses Hugging Face models (`fr-en` and `en-fr`) for translations.
* **Frontend**: Separate pages for login, registration, and translation with a simple and cute styling.
* **Dockerized Setup**: Both backend and frontend run in Docker containers.

---

## Technologies Used

* **Backend**: FastAPI, SQLAlchemy, PostgreSQL, JWT (via `python-jose`)
* **Frontend**: HTML, CSS, JavaScript (single script file)
* **Docker**: Docker Compose to run backend, frontend, and database together
* **External API**: Hugging Face Inference API for translations

---

## Project Structure

```
TALAITTIR/  
├── .pytest_cache/
├── backend/
│   ├── venv/
│   ├── .dockerignore
│   ├── .env
│   ├── .env.example
│   ├── .gitignore
│   ├── auth.py
│   ├── database.py
│   ├── Dockerfile
│   ├── main.py
│   └── requirements.txt
├── frontend/
│   ├── Dockerfile
│   ├── login.html
│   ├── nginx.conf
│   ├── register.html
│   ├── script.js
│   ├── style.css
│   └── translate.html
└── docker-compose.yml
└─ README.md
```

---

## Setup Instructions

### 1. Clone the Project

```bash
git clone https://github.com/chaimoma/talaittranslator.git

cd talaittranslator
```

### 2. Configure Environment

Create a `.env` file in `backend/` with:

```
SECRET_KEY=jwt_secret
HF_TOKEN=huggingface_api_token
DATABASE_URL=database_url
```

### 3. Run with Docker Compose

```bash
docker compose up --build -d
```

* Backend: `http://localhost:8000`
* Frontend: `http://localhost:3000`
* Database: PostgreSQL on port 5432

### 4. Access the App

* **Register** a new user at `/register.html`
* **Login** at `/login.html`
* Access **translation** at `/translate.html` (requires login)

---

## Notes

* The translation page is protected with JWT: users must log in first.
* Frontend is served via **Nginx** in Docker.
* No separate JS files are used; all logic is in `script.js`.
* Backend is fully dockerized and connects to PostgreSQL automatically.
* Removed unit tests to simplify the project and avoid import errors.

---


---

This README covers the full workflow from backend setup to frontend deployment using Docker, JWT authentication, and Hugging Face API integration.
