# 🎓 Student Management System

A professional Django web application for managing students, teachers, and courses with beautiful UI and animations.

## ✨ Features

- ✅ Student Registration with form validation
- ✅ Professional Bootstrap UI with animations
- ✅ Contact page with institution details
- ✅ Admin panel for data management
- ✅ Permanent database storage
- ✅ Responsive design

## 🚀 Quick Setup (5 Minutes)

### Prerequisites
- Python 3.8+
- Git

### Installation

#### Windows/Mac/Linux:
```bash
# 1. Clone the repository
git clone https://github.com/YOUR_USERNAME/student-management-system.git
cd student-management-system

# 2. Create virtual environment
python -m venv venv

# 3. Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# 4. Install dependencies
pip install django

# 5. Setup database
python manage.py makemigrations
python manage.py migrate

# 6. Create admin user
python manage.py createsuperuser

# 7. Add sample data
python setup_data.py

# 8. Run server
python manage.py runserver