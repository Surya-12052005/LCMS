# Legal Case Management System (LCMS)
A web-based Legal Case Management System built using Django for managing legal cases, hearings, clients, advocates, payments, and case-related expenses.

## Table of Contents
- [Prerequisites](#prerequisites)
- [Local Setup](#local-setup)
- [Running the App](#running-the-app)
- [Project Structure](#project-structure)
<!-- - [Environment Variables](#environment-variables) -->
<!-- - [Running Tests](#running-tests) -->

## Prerequisites
Before you begin, ensure you have the following installed:

- Python
- uv - An extremely fast Python package and project manager, written in Rust.

Install uv:

```bash
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

## Local Setup

1. **Clone the repository:**
   ```bash
   git clone git@github.com:ekikai/lcms.git
   cd lcms
   ```

2. **Install dependencies:**
   ```bash
   uv sync
   ```

4. **Apply migrations:**
   ```bash
   uv run manage.py migrate
   ```

5. **Create a superuser (for admin access):**
   ```bash
   uv run manage.py createsuperuser
   ```

6. **Populate the database with sample data (optional):**

   ```bash
   uv run manage.py seed_data --username testuser1
   ```

   Generate sample data for local development and testing. For additional options and customization:
   
   ```bash
   uv run manage.py seed_data --help
   ```

## Running the App
Start the development server:
```bash
uv run manage.py runserver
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
uv run manage.py test
``` -->

## Running Linting & Formatting
Run the following commands from the project root:
```bash
uv run ruff check        # Lint all files in the current directory.
uv run ruff check --fix  # Lint all files in the current directory and fix any fixable errors.
uv run ruff format       # Format all files in the current directory.
```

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
