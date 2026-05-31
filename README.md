# Legal Case Management System (LCMS)
A web-based Legal Case Management System built using Django for managing legal cases, hearings, clients, advocates, payments, and case-related expenses.

## Table of Contents
- [Prerequisites](#prerequisites)
- [Local Setup](#local-setup)
- [Running the App](#running-the-app)
- [Project Structure](#project-structure)
<!-- - [Running Tests](#running-tests) -->
<!-- - [Features](#features) -->
<!-- - [Environment Variables](#environment-variables) -->

<!-- ## Features
- User authentication and profiles.
- RESTful API endpoints for [Insert Feature].
- Automated background tasks with Celery (if applicable).
- Responsive frontend using [Insert Framework]. -->

## Prerequisites
Before you begin, ensure you have the following installed:
- Python 3.12+
- pip
- venv
<!-- - [Database Name] (e.g., PostgreSQL, MySQL) -->

## Local Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/ekikai/lcms.git
   cd lcms
   ```

2. **Create and activate a virtual environment:**
   ```bash
   # Windows
   python -m venv .venv
   .\.venv\Scripts\activate

   # macOS/Linux
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Apply migrations:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create a superuser (for admin access):**
   ```bash
   python manage.py createsuperuser
   ```

6. **Populate the database with sample data (optional):**

   ```bash
   python manage.py seed_data
   ```

   Generate sample data for local development and testing. For additional options and customization:
   
   ```bash
   python manage.py seed_data --help
   ```

## Running the App
Start the development server:
```bash
python manage.py runserver
```
The app will be available at `http://127.0.0.1:8000/`

<!-- ## Environment Variables
Create a `.env` file in the root directory and add the following:
```env
DEBUG=True
SECRET_KEY=your_secret_key_here
DATABASE_URL=postgres://user:password@localhost:5432/dbname
```

## Running Tests
To run the automated tests for this system, use:
```bash
python manage.py test
``` -->

## Project Structure

```text
lcms/
│
├── core/                 # Main application
│   ├── models.py         # Database models
│   ├── admin.py          # Admin configurations
│   ├── views.py
│   └── migrations/
│
├── lcms/                 # Project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── manage.py
├── requirements.txt      # Project dependencies
└── README.md
```
