<div align="center">

# ⚡ Flask REST API Boilerplate
### Production-Ready, Modular & Scalable RESTful API Architecture with Flask, SQLAlchemy & Marshmallow

[![Python Version](https://img.shields.io/badge/python-3.10%20%7C%203.11%20%7C%203.12-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.x-black.svg?logo=flask)](https://flask.palletsprojects.com/)
[![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.x-red.svg)](https://www.sqlalchemy.org/)
[![Marshmallow](https://img.shields.io/badge/Marshmallow-3.x%20%7C%204.x-purple.svg)](https://marshmallow.readthedocs.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](http://makeapullrequest.com)

A modern, highly-extensible **Flask REST API Boilerplate** built using clean layered architecture and domain-driven modular design. Designed for developers building enterprise-grade, high-performance web APIs and microservices.

[Features](#-key-features) • [Project Structure](#-project-structure) • [Quick Start](#-quick-start) • [Module Generator](#-automated-module-generator)

</div>

---
## 🌟 Key Features

- Flask application factory
- SQLAlchemy database setup with automatic table creation
- Modular Todo and Health endpoints
- Marshmallow request validation and response serialization
- Consistent JSON responses
- Centralized application exception handlers
- CORS configuration through environment variables
- CLI module scaffolding
- Shared utilities and base model

## Tech Stack

- Python 3.10+
- Flask 3
- Flask-SQLAlchemy
- SQLAlchemy 2
- Flask-CORS
- Marshmallow 4
- python-dotenv

## 📁 Project Structure

```text
flask-scalable-boilerplate/
├── app/
│   ├── config/
│   │   ├── __init__.py
│   │   ├── base_model.py       # Shared SQLAlchemy base model
│   │   ├── config.py           # Environment-based configuration
│   │   └── database.py         # SQLAlchemy initialization
│   ├── exceptions/
│   │   ├── custom_exceptions.py
│   │   └── error_handler.py
│   ├── modules/
│   │   ├── health/
│   │   │   ├── health_controller.py
│   │   │   ├── health_route.py
│   │   │   ├── health_service.py
│   │   │   └── __init__.py
│   │   └── todo/
│   │       ├── todo_controller.py
│   │       ├── todo_model.py
│   │       ├── todo_routes.py
│   │       ├── todo_schemas.py
│   │       ├── todo_service.py
│   │       └── __init__.py
│   ├── utils/
│   │   ├── api_response.py
│   │   └── helpers.py
│   ├── module_register.py
│   └── __init__.py             # Application factory
├── .env.example
├── .gitignore
├── module_generator.py
├── requirements.txt
└── run.py
```

## 🚀 Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/rajivkr8207/flask-scalable-boilerplate.git
cd flask-scalable-boilerplate
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**

```cmd
python -m venv .venv
.venv\Scripts\activate.bat
```

**macOS/Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create `.env` from the example file:

**Windows:**

```cmd
copy .env.example .env
```

**macOS/Linux:**

```bash
cp .env.example .env
```

Add values for the following settings:

```env
SECRET_KEY=change-this-secret-key
DATABASE_URL=sqlite:///todo.db
FLASK_ENV=development
APPLICATION_NAME=FLASK-API
CORS_ORIGIN=http://localhost:3000
```

`CORS_ORIGIN` is optional and defaults to `*`. Separate multiple origins with commas.

### 5. Run the application

```bash
python run.py
```

The API is available at `http://127.0.0.1:5000`.

## API Endpoints

### Health

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/api/v1/health` | Application health and runtime information |

Example:

```bash
curl http://127.0.0.1:5000/api/v1/health
```

### Todos

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/api/v1/todos` | Create a todo |
| `GET` | `/api/v1/todos?page=1&limit=10` | List todos with pagination |
| `GET` | `/api/v1/todos/{id}` | Get one todo |
| `PUT` | `/api/v1/todos/{id}` | Update a todo |
| `PUT` | `/api/v1/todos/{id}/status` | Update todo fields, including status |
| `DELETE` | `/api/v1/todos/{id}` | Delete a todo |

Example:

```bash
curl http://127.0.0.1:5000/api/v1/todos
```
## ⚡ Automated Module Generator

Generate a new module scaffold:

```bash
python module_generator.py
```

Enter a lowercase module name, for example:

```text
Enter module name: payment
```

The generator creates the following files under `app/modules/payment/`:

```text
__init__.py
payment_model.py
payment_service.py
payment_controller.py
payment_route.py
payment_schemas.py
```

Module names must start with a letter and contain only lowercase letters, digits, or underscores.

After generating a module, implement its blueprint and register it in `app/module_register.py`:

```python
from app.modules.payment import payment_bp
from app.modules import todo_bp, health_bp


def Module_register(app):
    urlprefix = "/api/v1"
    app.register_blueprint(todo_bp, url_prefix=f"{urlprefix}/todos")
    app.register_blueprint(health_bp, url_prefix=f"{urlprefix}/health")
    app.register_blueprint(payment_bp, url_prefix=f"{urlprefix}/payments")
```

Then export the blueprint from `app/modules/payment/__init__.py` and add it to `app/modules/__init__.py` if used through the shared module package.

## Contributing

1. Fork the repository.
2. Create a feature branch.
3. Make and test your changes.
4. Commit with a descriptive message.
5. Open a pull request.
