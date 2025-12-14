"""
Script to display MongoDB data in formatted tables
"""
from pymongo import MongoClient
from tabulate import tabulate
from datetime import datetime

client = MongoClient('mongodb://localhost:27017/')

print("\n" + "="*100)
print("📊 MONGODB DATA - TABLE VIEW")
print("="*100)

# Database 1: attendance_system
attendance_system_db = client['attendance_system']

# Table 1: Student Login Accounts
print("\n" + "="*100)
print("🔐 TABLE: auth_users (Student Login Accounts)")
print("="*100)
auth_users = attendance_system_db.auth_users
users_data = []
for user in auth_users.find({}, {'password': 0}):
    users_data.append([
        str(user.get('_id')),
        user.get('username'),
        user.get('email'),
        user.get('userType'),
        user.get('status'),
        datetime.fromtimestamp(user.get('created_at', 0)).strftime('%Y-%m-%d %H:%M:%S') if user.get('created_at') else 'N/A'
    ])

if users_data:
    print(tabulate(users_data, 
                   headers=['ID', 'Username', 'Email', 'Type', 'Status', 'Created At'],
                   tablefmt='grid'))
else:
    print("No data found")

# Table 2: Teacher Login Accounts
print("\n" + "="*100)
print("👨‍🏫 TABLE: auth_teachers (Teacher Login Accounts)")
print("="*100)
auth_teachers = attendance_system_db.auth_teachers
teachers_data = []
for teacher in auth_teachers.find({}, {'password': 0}):
    teachers_data.append([
        str(teacher.get('_id')),
        teacher.get('username'),
        teacher.get('email'),
        teacher.get('employeeId'),
        teacher.get('department'),
        teacher.get('status'),
        datetime.fromtimestamp(teacher.get('created_at', 0)).strftime('%Y-%m-%d %H:%M:%S') if teacher.get('created_at') else 'N/A'
    ])

if teachers_data:
    print(tabulate(teachers_data, 
                   headers=['ID', 'Username', 'Email', 'Employee ID', 'Department', 'Status', 'Created At'],
                   tablefmt='grid'))
else:
    print("No data found")

# Database 2: facerecognition - Students with Face Data
print("\n" + "="*100)
print("👤 TABLE: students (Student Registrations with Face Data)")
print("="*100)
facerecognition_db = client['facerecognition']
students = facerecognition_db.students
students_data = []
for student in students.find({}):
    has_embedding = '✅ YES' if ('embedding' in student and student['embedding']) else '❌ NO'
    embedding_dims = len(student['embedding']) if ('embedding' in student and student['embedding']) else 0
    
    students_data.append([
        str(student.get('_id')),
        student.get('studentId'),
        student.get('studentName'),
        student.get('email'),
        student.get('department'),
        f"{student.get('year')} / Div {student.get('division')} / Sem {student.get('semester')}",
        student.get('phoneNumber'),
        has_embedding,
        str(embedding_dims) if embedding_dims > 0 else '-'
    ])

if students_data:
    print(tabulate(students_data, 
                   headers=['MongoDB ID', 'Student ID', 'Name', 'Email', 'Department', 'Year/Div/Sem', 'Phone', 'Face Registered', 'Embedding Dims'],
                   tablefmt='grid',
                   maxcolwidths=[24, 12, 20, 30, 20, 20, 12, 15, 10]))
else:
    print("No data found")

# Database 3: facerecognition_db - Attendance Records
print("\n" + "="*100)
print("📊 TABLE: attendance_records (Attendance Sessions)")
print("="*100)
facerecognition_db2 = client['facerecognition_db']
attendance_records = facerecognition_db2.attendance_records
attendance_data = []
for record in attendance_records.find({}):
    attendees_count = len(record.get('attendees', []))
    
    # Get list of attendee names
    attendee_names = []
    for att in record.get('attendees', [])[:3]:  # First 3 names
        attendee_names.append(att.get('name', 'Unknown'))
    
    attendees_str = ', '.join(attendee_names)
    if attendees_count > 3:
        attendees_str += f' ... (+{attendees_count - 3} more)'
    
    attendance_data.append([
        str(record.get('_id')),
        record.get('session_id', 'N/A'),
        record.get('subject', 'N/A'),
        record.get('class', 'N/A'),
        record.get('date', 'N/A'),
        attendees_count,
        attendees_str if attendees_str else 'None'
    ])

if attendance_data:
    print(tabulate(attendance_data, 
                   headers=['MongoDB ID', 'Session ID', 'Subject', 'Class', 'Date', 'Present', 'Attendees'],
                   tablefmt='grid',
                   maxcolwidths=[24, 15, 20, 20, 12, 8, 50]))
else:
    print("No data found")

# Show detailed attendance if exists
if attendance_records.count_documents({}) > 0:
    print("\n" + "="*100)
    print("📋 TABLE: Detailed Attendance Marks")
    print("="*100)
    
    for record in attendance_records.find({}).limit(5):
        attendees = record.get('attendees', [])
        if attendees:
            print(f"\n📅 Session: {record.get('subject')} | Class: {record.get('class')} | Date: {record.get('date')}")
            print("-" * 100)
            
            attendee_details = []
            for att in attendees:
                attendee_details.append([
                    att.get('studentId', 'N/A'),
                    att.get('name', 'Unknown'),
                    f"{att.get('confidence', 0):.2%}",
                    datetime.fromtimestamp(att.get('timestamp', 0)).strftime('%Y-%m-%d %H:%M:%S') if att.get('timestamp') else 'N/A'
                ])
            
            print(tabulate(attendee_details,
                          headers=['Student ID', 'Name', 'Confidence', 'Marked At'],
                          tablefmt='grid'))

print("\n" + "="*100)
print("📍 DATABASE SUMMARY")
print("="*100)

summary_data = [
    ['attendance_system', 'auth_users', attendance_system_db.auth_users.count_documents({})],
    ['attendance_system', 'auth_teachers', attendance_system_db.auth_teachers.count_documents({})],
    ['facerecognition', 'students', facerecognition_db.students.count_documents({})],
    ['facerecognition_db', 'attendance_records', facerecognition_db2.attendance_records.count_documents({})]
]

print(tabulate(summary_data,
               headers=['Database', 'Collection', 'Documents'],
               tablefmt='grid'))

print("\n" + "="*100)
print("✅ Data display complete!")
print("="*100 + "\n")

client.close()
