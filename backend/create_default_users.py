"""
Script to create default login credentials for the Attendance Management System
Run this script to add default users to the database
"""

from pymongo import MongoClient
from flask_bcrypt import Bcrypt
import time

# Initialize bcrypt
bcrypt = Bcrypt()

# MongoDB connection
MONGO_URI = "mongodb://localhost:27017/"
DB_NAME = "attendance_system"

# Default credentials
DEFAULT_STUDENT = {
    "username": "student",
    "email": "student@example.com",
    "password": "student123",
    "userType": "student",
    "status": "active"
}

DEFAULT_TEACHER = {
    "username": "teacher",
    "email": "teacher@example.com",
    "password": "teacher123",
    "employeeId": "T001",
    "department": "Computer Science",
    "userType": "teacher",
    "status": "active",
    "role": "teacher"
}

def create_default_users():
    """Create default student and teacher accounts"""
    try:
        # Connect to MongoDB
        client = MongoClient(MONGO_URI)
        db = client[DB_NAME]
        
        print("Creating default users...")
        print("-" * 60)
        
        # Create default student
        auth_users = db.auth_users
        existing_student = auth_users.find_one({"email": DEFAULT_STUDENT["email"]})
        
        if existing_student:
            print(f"✓ Student account already exists: {DEFAULT_STUDENT['email']}")
        else:
            student_doc = DEFAULT_STUDENT.copy()
            student_doc["password"] = bcrypt.generate_password_hash(DEFAULT_STUDENT["password"]).decode('utf-8')
            student_doc["created_at"] = time.time()
            auth_users.insert_one(student_doc)
            print(f"✓ Created student account")
            print(f"  Email: {DEFAULT_STUDENT['email']}")
            print(f"  Password: {DEFAULT_STUDENT['password']}")
        
        # Create default teacher
        auth_teachers = db.auth_teachers
        existing_teacher = auth_teachers.find_one({"email": DEFAULT_TEACHER["email"]})
        
        if existing_teacher:
            print(f"✓ Teacher account already exists: {DEFAULT_TEACHER['email']}")
        else:
            teacher_doc = DEFAULT_TEACHER.copy()
            teacher_doc["password"] = bcrypt.generate_password_hash(DEFAULT_TEACHER["password"]).decode('utf-8')
            teacher_doc["created_at"] = time.time()
            auth_teachers.insert_one(teacher_doc)
            print(f"✓ Created teacher account")
            print(f"  Email: {DEFAULT_TEACHER['email']}")
            print(f"  Password: {DEFAULT_TEACHER['password']}")
            print(f"  Employee ID: {DEFAULT_TEACHER['employeeId']}")
        
        print("-" * 60)
        print("\n✅ Default users setup complete!")
        print("\nDEFAULT LOGIN CREDENTIALS:")
        print("=" * 60)
        print("\nSTUDENT ACCOUNT:")
        print(f"  Email:    {DEFAULT_STUDENT['email']}")
        print(f"  Password: {DEFAULT_STUDENT['password']}")
        print(f"  Role:     Student")
        print("\nTEACHER ACCOUNT:")
        print(f"  Email:    {DEFAULT_TEACHER['email']}")
        print(f"  Password: {DEFAULT_TEACHER['password']}")
        print(f"  Role:     Teacher")
        print("=" * 60)
        
        client.close()
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False
    
    return True

if __name__ == "__main__":
    create_default_users()
