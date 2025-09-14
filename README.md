# Student Management System (Django)

This is a simple Django-based Student Management System scaffold. It includes:
- Role-based dashboards (teacher/admin and student)
- Models: Course, Student, Attendance, Grade
- Basic templates for login, dashboards, and marking attendance
- A management command to seed sample data

## Quick start (local, recommended SQLite)

1. Install Python 3.10+ and create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate   # on Windows use: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Apply migrations:
```bash
python manage.py migrate
```

4. (Optional) Create a superuser:
```bash
python manage.py createsuperuser
```

5. Seed sample data (creates admin/adminpass, teacher1/password, student1/password):
```bash
python manage.py seed
```

6. Run the development server:
```bash
python manage.py runserver
```

7. Open in browser:
- Dashboard & login: http://127.0.0.1:8000/ (use teacher1/password or student1/password)
- Admin panel: http://127.0.0.1:8000/admin/ (use admin/adminpass)

## Notes
- This scaffold uses SQLite for easy local testing. To use PostgreSQL, update `DATABASES` in settings.py and install `psycopg2-binary`.
- Add more features (CSV export, enrollment forms, REST API) as exercises.

