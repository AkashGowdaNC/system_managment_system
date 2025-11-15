import os
import django
import sqlite3
from pathlib import Path

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'student_management_system.settings')
django.setup()

from core.models import Student

def view_students_database():
    print("🎓 REGISTERED STUDENTS DATABASE")
    print("=" * 70)
    
    # Database file info
    db_path = Path('db.sqlite3')
    print(f"📁 Database File: {db_path.absolute()}")
    print(f"📏 Size: {db_path.stat().st_size} bytes")
    print()
    
    # Connect to SQLite directly
    conn = sqlite3.connect('db.sqlite3')
    cursor = conn.cursor()
    
    # Show student count
    cursor.execute("SELECT COUNT(*) FROM core_student")
    student_count = cursor.fetchone()[0]
    print(f"📊 TOTAL REGISTERED STUDENTS: {student_count}")
    print()
    
    # Show ALL STUDENT DATA
    if student_count > 0:
        print("👤 STUDENT DETAILS:")
        cursor.execute("""
            SELECT cs.id, cs.name, cs.email, cs.department, cc.title 
            FROM core_student cs 
            JOIN core_course cc ON cs.course_id = cc.id
            ORDER BY cs.id
        """)
        students = cursor.fetchall()
        
        for student in students:
            print(f"""
    🎯 STUDENT #{student[0]}
       📛 Name: {student[1]}
       📧 Email: {student[2]}
       🏫 Department: {student[3]}
       📚 Course: {student[4]}
       🔢 Database ID: {student[0]}
            """)
    else:
        print("   No students registered yet.")
        print("   Register students at: http://127.0.0.1:8000/register/")
    
    conn.close()
    

if __name__ == "__main__":
    view_students_database()