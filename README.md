# Training Tracker Web App

A lightweight, full-stack Django application designed to log and monitor athletic training sessions. This project was built to refresh core computer science and web development fundamentals, including MVC (Model-View-Controller) architecture, relational databases, and RESTful principles.

## Features
- **CRUD Functionality:** Create and Read training logs (Swim, Bike, Run).
- **Relational Database:** Uses SQLite to store workout metrics (distance, duration, notes).
- **Django Admin:** Built-in administrative interface for data management.
- **Form Handling:** Custom Django forms with validation and CSRF security.

## Tech Stack
- **Backend:** Python, Django
- **Frontend:** HTML5, CSS3 (Django Template Language)
- **Database:** SQLite3
- **Tools:** PyCharm, Git/GitHub, Virtualenv

---

python -m venv venv
venv\Scripts\activate

pip install django djangorestframework

python manage.py makemigrations
python manage.py migrate

python manage.py createsuperuser

python manage.py runserver
