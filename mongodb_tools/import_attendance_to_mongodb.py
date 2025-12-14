"""
Import Attendance CSV files to MongoDB
Scans Attendance folder and imports all CSV records
"""
from mongodb_integration import get_mongo_manager
from datetime import datetime
import csv
import os
from pathlib import Path
from tabulate import tabulate

def import_attendance_to_mongodb():
    """Import all attendance CSV files to MongoDB"""
    
    print("\n" + "="*100)
    print("📥 IMPORTING ATTENDANCE DATA TO MONGODB")
    print("="*100)
    
    mongo = get_mongo_manager()
    
    if not mongo.is_connected():
        print("\n❌ ERROR: Could not connect to MongoDB!")
        return
    
    print(f"\n✅ Connected to MongoDB: {mongo.db.name}")
    
    # Scan Attendance folder
    attendance_base = "Attendance"
    imported_sessions = 0
    imported_records = 0
    
    if not os.path.exists(attendance_base):
        print(f"\n❌ Attendance folder not found: {attendance_base}")
        return
    
    # Find all CSV files in subdirectories
    csv_files = []
    for root, dirs, files in os.walk(attendance_base):
        for file in files:
            if file.endswith('.csv'):
                csv_files.append(os.path.join(root, file))
    
    print(f"\n📂 Found {len(csv_files)} attendance CSV files")
    
    for csv_file in csv_files:
        try:
            # Parse filename to get session info
            # Example: Attendance/MIR/mir_2025-12-07_11-23-58.csv
            rel_path = os.path.relpath(csv_file, attendance_base)
            parts = rel_path.split(os.sep)
            
            if len(parts) >= 2:
                subject = parts[0]  # MIR, Algo, DBMS, etc.
                filename = parts[1]
                
                # Extract date and time from filename
                # Format: subject_YYYY-MM-DD_HH-MM-SS.csv
                if '_' in filename:
                    name_parts = filename.replace('.csv', '').split('_')
                    if len(name_parts) >= 3:
                        date_str = name_parts[-2]  # YYYY-MM-DD
                        time_str = name_parts[-1]  # HH-MM-SS
                        session_name = f"{subject} - {date_str} {time_str.replace('-', ':')}"
                    else:
                        session_name = f"{subject} - {filename}"
                else:
                    session_name = f"{subject} - {filename}"
                
                # Read CSV file
                with open(csv_file, 'r', encoding='utf-8') as f:
                    reader = csv.DictReader(f)
                    rows = list(reader)
                    
                    if not rows:
                        continue
                    
                    # Get or create attendance session
                    session_doc = {
                        "session_name": session_name,
                        "subject": subject,
                        "date": date_str if 'date_str' in locals() else datetime.now().strftime("%Y-%m-%d"),
                        "file_path": csv_file,
                        "imported_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    }
                    
                    # Add attendees
                    attendees = []
                    for row in rows:
                        # CSV columns: Enrollment, Name, Date, Time
                        enrollment = row.get('Enrollment', '').strip()
                        name = row.get('Name', '').strip()
                        date = row.get('Date', '').strip()
                        time = row.get('Time', '').strip()
                        
                        if enrollment and name:
                            attendees.append({
                                "enrollment": enrollment,
                                "name": name,
                                "timestamp": f"{date} {time}" if date and time else datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                            })
                            imported_records += 1
                    
                    if attendees:
                        session_doc["attendees"] = attendees
                        
                        # Insert to MongoDB (using session_name as unique key)
                        mongo.attendance_collection.update_one(
                            {"session_name": session_name},
                            {"$set": session_doc},
                            upsert=True
                        )
                        
                        imported_sessions += 1
                        print(f"   ✅ {session_name}: {len(attendees)} students")
        
        except Exception as e:
            print(f"   ❌ Error importing {csv_file}: {e}")
    
    print(f"\n📊 Import Summary:")
    print(f"   Sessions imported: {imported_sessions}")
    print(f"   Total attendance records: {imported_records}")
    
    # Now show the data
    print("\n" + "="*100)
    print("📋 ATTENDANCE DATA IN MONGODB")
    print("="*100)
    
    try:
        attendance_records = list(mongo.attendance_collection.find({}))
        
        if attendance_records:
            attendance_data = []
            for record in attendance_records:
                session_name = record.get('session_name', 'N/A')
                subject = record.get('subject', 'N/A')
                date = record.get('date', 'N/A')
                attendees = record.get('attendees', [])
                
                for attendee in attendees:
                    attendance_data.append([
                        subject,
                        date,
                        attendee.get('enrollment', 'N/A'),
                        attendee.get('name', 'N/A'),
                        attendee.get('timestamp', 'N/A')
                    ])
            
            if attendance_data:
                print(tabulate(attendance_data,
                              headers=['Subject', 'Date', 'Enrollment', 'Name', 'Time'],
                              tablefmt='grid',
                              maxcolwidths=[15, 12, 12, 25, 20]))
                print(f"\nTotal Attendance Marks: {len(attendance_data)}")
            else:
                print("No attendance marks found")
        else:
            print("No attendance sessions found")
    except Exception as e:
        print(f"Error displaying attendance: {e}")
    
    # Show statistics
    print("\n" + "="*100)
    print("📈 UPDATED DATABASE STATISTICS")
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
            ["Total Students in DB", total_students],
            ["Total Attendance Sessions", total_sessions],
            ["Today's Sessions", today_sessions],
            ["Total Attendance Marks", total_marks],
            ["Recently Imported", imported_sessions],
            ["Database Name", mongo.db.name]
        ]
        
        print(tabulate(stats_data, headers=['Metric', 'Value'], tablefmt='grid'))
    except Exception as e:
        print(f"Error loading stats: {e}")
    
    print("\n" + "="*100)
    print("✅ Import and display complete!")
    print("="*100 + "\n")
    
    mongo.close()

if __name__ == "__main__":
    import_attendance_to_mongodb()
