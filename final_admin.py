 
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'student_management_system.settings')
django.setup()

from django.contrib.auth.models import User

try:
    # Create the user step by step
    user = User(
        username='akash',
        email='admin@gmail.com',
        is_staff=True,
        is_superuser=True,
        is_active=True
    )
    user.set_password('akashgowda4142')
    user.save()
    print("🎉 SUPERUSER CREATED SUCCESSFULLY!")
    print("Username: akash")
    print("Password: akashgowda4142")
    print("Email: admin@gmail.com")
    print("\nGo to: http://127.0.0.1:8000/admin/")
    print("Login with the above credentials!")
    
except Exception as e:
    print(f"Error: {e}")