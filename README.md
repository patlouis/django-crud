# Django Employee CRUD

A simple employee management app built with Django. You can add, view, update and delete employee records (CRUD) through a small web interface.

## Screenshots

### Employee list
![Employee list](screenshots/home.png)

### Add employee
![Add employee form](screenshots/add-employee.png)

### Update employee
![Update employee form](screenshots/update-employee.png)

## Features

- List all employees in a table
- Add a new employee (ID, name, department)
- Update an existing employee, with the form pre-filled with their current data
- Delete an employee, with a confirmation prompt (POST-only, CSRF-protected)

## Tech stack

- Python 3
- Django 6.1
- SQLite (Django's default database)
- HTML templates + plain CSS

## Getting started

### 1. Clone the repository

```bash
git clone https://github.com/patlouis/django-crud.git
cd django-crud
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up the database

```bash
python manage.py migrate
```

### 5. Run the development server

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

## Configuration

The secret key is read from the `DJANGO_SECRET_KEY` environment variable. If it isn't set, a development-only placeholder is used, which is fine for running locally. Set a real key before deploying anywhere:

```bash
# Windows (PowerShell)
$env:DJANGO_SECRET_KEY = "your-secret-key"

# macOS / Linux
export DJANGO_SECRET_KEY="your-secret-key"
```

## Project structure

```
├── crud_operations/      # Project settings and root URL config
├── employee/             # The employee app
│   ├── models.py         # Employee model
│   ├── views.py          # Create, read, update, delete views
│   ├── urls.py           # App routes
│   ├── templates/        # home, create and update pages
│   └── static/style.css  # Styles
├── screenshots/          # Images used in this README
├── manage.py
└── requirements.txt
```

## URLs

| Path | Description |
|---|---|
| `/` | Employee list |
| `/create_employee/` | Add employee form |
| `/update_employee/<id>/` | Update employee form |
| `/delete_employee/<id>/` | Delete employee (POST only) |
