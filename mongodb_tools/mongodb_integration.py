"""
MongoDB Integration Module for Attendance System
Syncs student data between CSV files and MongoDB
"""
from pymongo import MongoClient
from datetime import datetime
import csv
import os

# MongoDB Configuration
MONGODB_URI = "mongodb://localhost:27017/"
DB_NAME = "attendance_system"

class MongoDBManager:
    def __init__(self):
        try:
            self.client = MongoClient(MONGODB_URI)
            self.db = self.client[DB_NAME]
            self.students_collection = self.db.students
            self.attendance_collection = self.db.attendance_records
            print("✅ MongoDB connected successfully")
        except Exception as e:
            print(f"⚠️  MongoDB connection failed: {e}")
            self.client = None
            self.db = None
    
    def is_connected(self):
        """Check if MongoDB is connected"""
        return self.client is not None
    
    def add_student(self, enrollment, name, registered_on=None):
        """Add or update student in MongoDB"""
        if not self.is_connected():
            return False
        
        try:
            if registered_on is None:
                registered_on = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            student_data = {
                "enrollment": enrollment,
                "name": name,
                "registered_on": registered_on,
                "updated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            
            # Upsert (update if exists, insert if not)
            self.students_collection.update_one(
                {"enrollment": enrollment},
                {"$set": student_data},
                upsert=True
            )
            return True
        except Exception as e:
            print(f"Error adding student to MongoDB: {e}")
            return False
    
    def get_student(self, enrollment):
        """Get student by enrollment ID"""
        if not self.is_connected():
            return None
        
        try:
            return self.students_collection.find_one({"enrollment": enrollment})
        except Exception:
            return None
    
    def get_all_students(self):
        """Get all students from MongoDB"""
        if not self.is_connected():
            return []
        
        try:
            return list(self.students_collection.find({}))
        except Exception:
            return []
    
    def remove_student(self, enrollment):
        """Remove student from MongoDB"""
        if not self.is_connected():
            return False
        
        try:
            result = self.students_collection.delete_one({"enrollment": enrollment})
            return result.deleted_count > 0
        except Exception as e:
            print(f"Error removing student from MongoDB: {e}")
            return False
    
    def sync_from_csv(self, csv_path):
        """Sync students from CSV to MongoDB"""
        if not self.is_connected():
            return 0
        
        if not os.path.exists(csv_path):
            return 0
        
        synced = 0
        try:
            with open(csv_path, 'r', newline='', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    enrollment = row.get('Enrollment', '').strip()
                    name = row.get('Name', '').strip()
                    registered_on = row.get('RegisteredOn', '').strip()
                    
                    if enrollment and name:
                        if self.add_student(enrollment, name, registered_on):
                            synced += 1
        except Exception as e:
            print(f"Error syncing from CSV: {e}")
        
        return synced
    
    def sync_to_csv(self, csv_path):
        """Sync students from MongoDB to CSV"""
        if not self.is_connected():
            return 0
        
        try:
            students = self.get_all_students()
            
            # Ensure directory exists
            os.makedirs(os.path.dirname(csv_path) or ".", exist_ok=True)
            
            # Write to CSV
            with open(csv_path, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow(['Enrollment', 'Name', 'RegisteredOn'])
                
                for student in students:
                    writer.writerow([
                        student.get('enrollment', ''),
                        student.get('name', ''),
                        student.get('registered_on', '')
                    ])
            
            return len(students)
        except Exception as e:
            print(f"Error syncing to CSV: {e}")
            return 0
    
    def record_attendance(self, session_name, student_enrollment, student_name, timestamp=None):
        """Record attendance in MongoDB"""
        if not self.is_connected():
            return False
        
        try:
            if timestamp is None:
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            date_str = datetime.now().strftime("%Y-%m-%d")
            
            # Update or create attendance record for the session
            self.attendance_collection.update_one(
                {
                    "session_name": session_name,
                    "date": date_str
                },
                {
                    "$push": {
                        "attendees": {
                            "enrollment": student_enrollment,
                            "name": student_name,
                            "timestamp": timestamp
                        }
                    },
                    "$setOnInsert": {
                        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    }
                },
                upsert=True
            )
            return True
        except Exception as e:
            print(f"Error recording attendance: {e}")
            return False
    
    def get_attendance_summary(self, date=None):
        """Get attendance summary for a date"""
        if not self.is_connected():
            return []
        
        try:
            if date is None:
                date = datetime.now().strftime("%Y-%m-%d")
            
            return list(self.attendance_collection.find({"date": date}))
        except Exception:
            return []
    
    def close(self):
        """Close MongoDB connection"""
        if self.client:
            self.client.close()
            print("MongoDB connection closed")

# Singleton instance
_mongo_manager = None

def get_mongo_manager():
    """Get or create MongoDB manager instance"""
    global _mongo_manager
    if _mongo_manager is None:
        _mongo_manager = MongoDBManager()
    return _mongo_manager
