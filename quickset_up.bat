@echo off
echo 🚀 Setting up Student Management System...
echo.

echo 📦 Creating virtual environment...
python -m venv venv

echo 🔧 Activating environment...
call venv\Scripts\activate

echo 📥 Installing Django...
pip install django

echo 🗃️ Setting up database...
python manage.py makemigrations
python manage.py migrate

echo 📊 Adding sample data...
python setup_data.py

echo.
echo ✅ Setup completed successfully!
echo.
echo 🎯 Next steps:
echo 1. Create admin: python manage.py createsuperuser
echo 2. Run server: python manage.py runserver
echo 3. Open: http://127.0.0.1:8000/
echo.
pause