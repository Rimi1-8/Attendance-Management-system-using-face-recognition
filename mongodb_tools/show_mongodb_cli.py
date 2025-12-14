"""
Command-line MongoDB Database Viewer
Shows students and attendance in formatted tables
"""
from mongodb_integration import get_mongo_manager
from tabulate import tabulate
from datetime import datetime

def show_database():
    print("\n" + "="*100)
    print("📊 MONGODB DATABASE VIEWER - ATTENDANCE SYSTEM")
    print("="*100)
    
    # Get MongoDB manager
    mongo = get_mongo_manager()
    
    if not mongo.is_connected():
        print("\n❌ ERROR: Could not connect to MongoDB!")
        print("Make sure MongoDB is running on localhost:27017")
        return
    
    print(f"\n✅ Connected to MongoDB: {mongo.db.name}")
    
    # Sync from CSV first
    csv_path = "./StudentDetails/studentdetails.csv"
    print(f"\n🔄 Syncing from CSV: {csv_path}")
    synced = mongo.sync_from_csv(csv_path)
    print(f"   Synced {synced} students to MongoDB")
    
    # Show Students
    print("\n" + "="*100)
    print("👥 STUDENTS TABLE")
    print("="*100)
    
    students = mongo.get_all_students()
    
    if students:
        student_data = []
        for student in students:
            student_data.append([
                student.get('enrollment', 'N/A'),
                student.get('name', 'N/A'),
                student.get('registered_on', 'N/A'),
                student.get('updated_at', 'N/A')
            ])
        
        print(tabulate(student_data,
                      headers=['Enrollment ID', 'Name', 'Registered On', 'Last Updated'],
                      tablefmt='grid'))
        print(f"\nTotal Students: {len(students)}")
    else:
        print("No students found in database")
    
    # Show Attendance Records
    print("\n" + "="*100)
    print("📋 ATTENDANCE RECORDS TABLE")
    print("="*100)
    
    try:
        attendance_records = list(mongo.attendance_collection.find({}))
        
        if attendance_records:
            attendance_data = []
            for record in attendance_records:
                date = record.get('date', 'N/A')
                session_name = record.get('session_name', 'N/A')
                attendees = record.get('attendees', [])
                
                for attendee in attendees:
                    attendance_data.append([
                        date,
                        session_name,
                        attendee.get('enrollment', 'N/A'),
                        attendee.get('name', 'N/A'),
                        attendee.get('timestamp', 'N/A')
                    ])
            
            if attendance_data:
                print(tabulate(attendance_data,
                              headers=['Date', 'Session Name', 'Enrollment', 'Name', 'Time'],
                              tablefmt='grid'))
                print(f"\nTotal Attendance Marks: {len(attendance_data)}")
            else:
                print("No attendance marks found")
        else:
            print("No attendance sessions found in database")
    except Exception as e:
        print(f"Error loading attendance: {e}")
    
    # Show Statistics
    print("\n" + "="*100)
    print("📈 DATABASE STATISTICS")
    print("="*100)
    
    try:
        total_students = mongo.students_collection.count_documents({})
        total_sessions = mongo.attendance_collection.count_documents({})
        
        today = datetime.now().strftime("%Y-%m-%d")
        today_sessions = mongo.attendance_collection.count_documents({"date": today})
        
        total_marks = 0
        for record in mongo.attendance_collection.find({}):
            total_marks += len(record.get('attendees', []))
        
        stats_data = [
            ["Total Students", total_students],
            ["Total Attendance Sessions", total_sessions],
            ["Today's Sessions", today_sessions],
            ["Total Attendance Marks", total_marks],
            ["Database Name", mongo.db.name],
            ["Connection URI", "mongodb://localhost:27017/"]
        ]
        
        print(tabulate(stats_data, headers=['Metric', 'Value'], tablefmt='grid'))
    except Exception as e:
        print(f"Error loading stats: {e}")
    
    print("\n" + "="*100)
    print("✅ Database view complete!")
    print("="*100 + "\n")
    
    mongo.close()

if __name__ == "__main__":
    show_database()
