commands
1. python manage.py check
Checks project configuration and errors.

2. python manage.py makemigrations
Generates database migration files based on model changes.

3. python manage.py migrate
Applies migrations and creates/updates database tables.

4. python manage.py showmigrations accounts
Verify the migration

# project setup
mkdir warehouse-management
cd warehouse-management

mkdir warehouse_backend warehouse_frontend

cd warehouse_backend
git init

python3 -m venv venv
source venv/bin/activate

pip install django djangorestframework

pip freeze > requirements.txt

django-admin startproject config .

python manage.py startapp accounts

# . Run and verify

Activate virtual environment
source venv/bin/activate

Check Django configuration
python manage.py check

Generate migration for accounts
python manage.py makemigrations accounts

Apply database migrations (not executed yet)
python manage.py migrate

Start development server (not executed yet)
python manage.py runserver

# Useful Git commands
git status
git add .
git commit -m "chore: initialize Django backend project"

| Feature                |Admin | Auditor | Technician |
| View warehouse map     | Yes  | Yes     | Yes |
| View pallet details    | Yes  | Yes     | Yes |
| View shuttle status    | Yes  | Yes     | Yes |
| View auditor dashboard | Yes  | Yes     | No  |
| Load/unload pallets    | Yes  | No      | Yes |
| Manage users           | Yes  | No      | No  |