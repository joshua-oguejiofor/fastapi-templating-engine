# FastAPI HTML Email Test Application
#(templating engine)

A simple FastAPI application demonstrating how to send  styled HTML emails using Jinja2 templates. 
The project utilizes template inheritance, allowing all email templates to share a common layout through a `base.html` file.

This project is intended as a learning resource for understanding HTML email templating and asynchronous email delivery in FastAPI.

---

## Tech Stack

- FastAPI
- Uvicorn
- Jinja2
- aiosmtplib

---

## Features

- Send HTML emails asynchronously using `aiosmtplib`.
- Render email templates with Jinja2.
- Reuse a common email layout through template inheritance (`base.html`).
- Easily create multiple email templates while maintaining a consistent design.
- Simple project structure suitable for learning and future expansion.

---

## Project Structure

```text
.
├── app
│   ├── main.py
│   ├── email_service.py
│   └── templates
│       ├── base.html
│       └── verify_email.html
├── requirements.txt
└── README.md
```

---

## How It Works

1. A user triggers an endpoint in FastAPI.
2. FastAPI loads the appropriate Jinja2 template.
3. The template inherits the common layout from `base.html`.
4. Dynamic data is injected into the template.
5. The rendered HTML is sent asynchronously using `aiosmtplib`.

---

## Running the Application

### 1. Clone the repository

```bash
git clone <repository-url>
cd <repository-name>
```

### 2. Create a virtual environment

#### Linux/macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

#### Windows (Command Prompt)

```cmd
python -m venv .venv
.venv\Scripts\activate
```

#### Windows (PowerShell)

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

---

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Configure environment variables

Create a `.env` file in the project root.

Example:

```env
MAIL_USERNAME=your_email@gmail.com
MAIL_PASSWORD=your_app_password
MAIL_FROM=your_email@gmail.com
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
```

---

### 5. Run the application

```bash
uvicorn main:app --reload
```

Replace `main` if your application's entry point is different.

---

## Email Template Inheritance

This project uses Jinja2 template inheritance to avoid repeating HTML across multiple email templates.

Example:

**base.html**

Contains the common email structure:

- Header
- Main stylings
- Branding

Individual templates extend the base layout.

Example:

```jinja
{% extends "base.html" %}

{% block content %}
<h2>Email Verification</h2>

<p>Hello {{ first_name }},</p>

<p>Please verify your email by clicking the button below.</p>
{% endblock %}
```

This keeps all email templates clean, reusable, and easy to maintain.

---

## API Documentation

Once the server is running, visit:

- Swagger UI

```
http://127.0.0.1:8000/docs
```

- ReDoc

```
http://127.0.0.1:8000/redoc
```

---

## Author

**Joshua Oguejiofor**




###### Growing daly, building new experince, and open for corrections.

