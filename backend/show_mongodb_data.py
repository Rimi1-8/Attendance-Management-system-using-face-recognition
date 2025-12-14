"""
Script to show all data stored in MongoDB
"""
from pymongo import MongoClient
from datetime import datetime

client = MongoClient('mongodb://localhost:27017/')

print("\n" + "="*80)
print("📊 MONGODB DATA STORAGE OVERVIEW")
print("="*80)

# List all databases
print("\n🗄️  DATABASES:")
for db_name in client.list_database_names():
    if db_name not in ['admin', 'config', 'local']:
        db = client[db_name]
        print(f"\n  📁 {db_name}")
        
        # List collections in this database
        collections = db.list_collection_names()
        for coll_name in collections:
            collection = db[coll_name]
            count = collection.count_documents({})
            print(f"     └─ 📋 {coll_name}: {count} documents")

# Show detailed data from main databases
print("\n" + "="*80)
print("📄 DETAILED DATA")
print("="*80)

# 1. Authentication Data
print("\n🔐 AUTHENTICATION DATA:")
print("-" * 80)

attendance_system_db = client['attendance_system']

# Students auth
auth_users = attendance_system_db.auth_users
print(f"\n👨‍🎓 Student Accounts ({auth_users.count_documents({})}):")
for user in auth_users.find({}, {'password': 0}):  # Hide passwords
    print(f"  • {user.get('username')} ({user.get('email')})")
    print(f"    Status: {user.get('status')}, Type: {user.get('userType')}")

# Teachers auth
auth_teachers = attendance_system_db.auth_teachers
print(f"\n👨‍🏫 Teacher Accounts ({auth_teachers.count_documents({})}):")
for teacher in auth_teachers.find({}, {'password': 0}):  # Hide passwords
    print(f"  • {teacher.get('username')} ({teacher.get('email')})")
    print(f"    Employee ID: {teacher.get('employeeId')}, Dept: {teacher.get('department')}")
    print(f"    Status: {teacher.get('status')}, Type: {teacher.get('userType')}")

# 2. Student Registration Data (Face Recognition)
print("\n" + "-" * 80)
print("👤 STUDENT REGISTRATIONS (With Face Data):")
print("-" * 80)

facerecognition_db = client['facerecognition']
students = facerecognition_db.students

print(f"\nTotal Students Registered: {students.count_documents({})}")
for student in students.find({}):
    print(f"\n  📝 {student.get('studentName')} (ID: {student.get('studentId')})")
    print(f"     Email: {student.get('email')}")
    print(f"     Department: {student.get('department')}, Year: {student.get('year')}")
    print(f"     Division: {student.get('division')}, Semester: {student.get('semester')}")
    print(f"     Phone: {student.get('phoneNumber')}")
    
    # Check if face embedding exists
    if 'embedding' in student and student['embedding']:
        embedding_length = len(student['embedding']) if isinstance(student['embedding'], list) else 0
        print(f"     ✅ Face Registered: YES (Embedding: {embedding_length} dimensions)")
    else:
        print(f"     ❌ Face Registered: NO")

# 3. Attendance Records
print("\n" + "-" * 80)
print("📊 ATTENDANCE RECORDS:")
print("-" * 80)

facerecognition_db2 = client['facerecognition_db']
attendance_records = facerecognition_db2.attendance_records

print(f"\nTotal Attendance Sessions: {attendance_records.count_documents({})}")

for record in attendance_records.find().limit(10):  # Show last 10 sessions
    print(f"\n  📅 Session ID: {record.get('session_id', 'N/A')}")
    print(f"     Subject: {record.get('subject', 'N/A')}")
    print(f"     Class: {record.get('class', 'N/A')}")
    print(f"     Date: {record.get('date', 'N/A')}")
    
    attendees = record.get('attendees', [])
    print(f"     Present: {len(attendees)} students")
    
    if attendees:
        print(f"     Students:")
        for att in attendees[:5]:  # Show first 5
            name = att.get('name', 'Unknown')
            student_id = att.get('studentId', 'N/A')
            confidence = att.get('confidence', 0)
            print(f"       • {name} ({student_id}) - Confidence: {confidence:.2%}")
        
        if len(attendees) > 5:
            print(f"       ... and {len(attendees) - 5} more")

print("\n" + "="*80)
print("💾 DATA STORAGE LOCATIONS:")
print("="*80)
print("""
Database: attendance_system
  └─ auth_users (Student login accounts)
  └─ auth_teachers (Teacher login accounts)

Database: facerecognition
  └─ students (Student details + face embeddings)

Database: facerecognition_db
  └─ attendance_records (Attendance sessions & marks)
""")

print("="*80)
print("✅ Data inspection complete!")
print("="*80 + "\n")

client.close()
