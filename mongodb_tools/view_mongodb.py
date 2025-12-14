"""
MongoDB Database Viewer for Attendance System
Shows all students and attendance records in formatted tables
"""
import tkinter as tk
from tkinter import ttk, messagebox
from mongodb_integration import get_mongo_manager
from datetime import datetime

class DatabaseViewer(tk.Tk):
    def __init__(self):
        super().__init__()
        
        self.title("MongoDB Database Viewer - Attendance System")
        self.geometry("1200x700")
        self.configure(bg="#f0f0f0")
        
        # Get MongoDB manager
        self.mongo = get_mongo_manager()
        
        if not self.mongo.is_connected():
            messagebox.showerror("Connection Error", 
                                "Could not connect to MongoDB!\nMake sure MongoDB is running on localhost:27017")
            self.destroy()
            return
        
        # Create UI
        self.create_widgets()
        self.load_data()
    
    def create_widgets(self):
        # Title
        title_frame = tk.Frame(self, bg="#2c3e50", height=80)
        title_frame.pack(fill=tk.X)
        title_frame.pack_propagate(False)
        
        title_label = tk.Label(title_frame, 
                              text="📊 MongoDB Database Viewer",
                              font=("Segoe UI", 24, "bold"),
                              bg="#2c3e50",
                              fg="white")
        title_label.pack(pady=20)
        
        # Notebook for tabs
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Students Tab
        students_frame = tk.Frame(self.notebook, bg="white")
        self.notebook.add(students_frame, text="👥 Students")
        self.create_students_tab(students_frame)
        
        # Attendance Tab
        attendance_frame = tk.Frame(self.notebook, bg="white")
        self.notebook.add(attendance_frame, text="📋 Attendance Records")
        self.create_attendance_tab(attendance_frame)
        
        # Stats Tab
        stats_frame = tk.Frame(self.notebook, bg="white")
        self.notebook.add(stats_frame, text="📈 Statistics")
        self.create_stats_tab(stats_frame)
        
        # Buttons
        button_frame = tk.Frame(self, bg="#f0f0f0", height=60)
        button_frame.pack(fill=tk.X, padx=10, pady=5)
        button_frame.pack_propagate(False)
        
        refresh_btn = tk.Button(button_frame,
                               text="🔄 Refresh Data",
                               command=self.load_data,
                               font=("Segoe UI", 11, "bold"),
                               bg="#3498db",
                               fg="white",
                               relief=tk.FLAT,
                               padx=20,
                               pady=10,
                               cursor="hand2")
        refresh_btn.pack(side=tk.LEFT, padx=5)
        
        sync_csv_btn = tk.Button(button_frame,
                                text="📂 Sync from CSV",
                                command=self.sync_from_csv,
                                font=("Segoe UI", 11, "bold"),
                                bg="#2ecc71",
                                fg="white",
                                relief=tk.FLAT,
                                padx=20,
                                pady=10,
                                cursor="hand2")
        sync_csv_btn.pack(side=tk.LEFT, padx=5)
        
        close_btn = tk.Button(button_frame,
                             text="❌ Close",
                             command=self.destroy,
                             font=("Segoe UI", 11, "bold"),
                             bg="#e74c3c",
                             fg="white",
                             relief=tk.FLAT,
                             padx=20,
                             pady=10,
                             cursor="hand2")
        close_btn.pack(side=tk.RIGHT, padx=5)
    
    def create_students_tab(self, parent):
        # Header
        header = tk.Label(parent,
                         text="Registered Students in MongoDB",
                         font=("Segoe UI", 16, "bold"),
                         bg="white",
                         fg="#2c3e50")
        header.pack(pady=10)
        
        # Treeview
        tree_frame = tk.Frame(parent, bg="white")
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Scrollbars
        y_scroll = tk.Scrollbar(tree_frame)
        y_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        
        x_scroll = tk.Scrollbar(tree_frame, orient=tk.HORIZONTAL)
        x_scroll.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Create treeview
        self.students_tree = ttk.Treeview(tree_frame,
                                         columns=("Enrollment", "Name", "Registered On", "Updated At"),
                                         show="headings",
                                         yscrollcommand=y_scroll.set,
                                         xscrollcommand=x_scroll.set,
                                         height=15)
        
        y_scroll.config(command=self.students_tree.yview)
        x_scroll.config(command=self.students_tree.xview)
        
        # Configure columns
        self.students_tree.heading("Enrollment", text="Enrollment ID")
        self.students_tree.heading("Name", text="Student Name")
        self.students_tree.heading("Registered On", text="Registered On")
        self.students_tree.heading("Updated At", text="Last Updated")
        
        self.students_tree.column("Enrollment", width=150, anchor=tk.CENTER)
        self.students_tree.column("Name", width=250, anchor=tk.W)
        self.students_tree.column("Registered On", width=200, anchor=tk.CENTER)
        self.students_tree.column("Updated At", width=200, anchor=tk.CENTER)
        
        # Alternating row colors
        self.students_tree.tag_configure('oddrow', background='#f9f9f9')
        self.students_tree.tag_configure('evenrow', background='white')
        
        self.students_tree.pack(fill=tk.BOTH, expand=True)
    
    def create_attendance_tab(self, parent):
        # Header
        header = tk.Label(parent,
                         text="Attendance Records in MongoDB",
                         font=("Segoe UI", 16, "bold"),
                         bg="white",
                         fg="#2c3e50")
        header.pack(pady=10)
        
        # Treeview
        tree_frame = tk.Frame(parent, bg="white")
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Scrollbars
        y_scroll = tk.Scrollbar(tree_frame)
        y_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        
        x_scroll = tk.Scrollbar(tree_frame, orient=tk.HORIZONTAL)
        x_scroll.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Create treeview
        self.attendance_tree = ttk.Treeview(tree_frame,
                                           columns=("Date", "Session", "Enrollment", "Name", "Timestamp"),
                                           show="headings",
                                           yscrollcommand=y_scroll.set,
                                           xscrollcommand=x_scroll.set,
                                           height=15)
        
        y_scroll.config(command=self.attendance_tree.yview)
        x_scroll.config(command=self.attendance_tree.xview)
        
        # Configure columns
        self.attendance_tree.heading("Date", text="Date")
        self.attendance_tree.heading("Session", text="Session Name")
        self.attendance_tree.heading("Enrollment", text="Enrollment ID")
        self.attendance_tree.heading("Name", text="Student Name")
        self.attendance_tree.heading("Timestamp", text="Time")
        
        self.attendance_tree.column("Date", width=120, anchor=tk.CENTER)
        self.attendance_tree.column("Session", width=200, anchor=tk.W)
        self.attendance_tree.column("Enrollment", width=150, anchor=tk.CENTER)
        self.attendance_tree.column("Name", width=250, anchor=tk.W)
        self.attendance_tree.column("Timestamp", width=180, anchor=tk.CENTER)
        
        # Alternating row colors
        self.attendance_tree.tag_configure('oddrow', background='#f9f9f9')
        self.attendance_tree.tag_configure('evenrow', background='white')
        
        self.attendance_tree.pack(fill=tk.BOTH, expand=True)
    
    def create_stats_tab(self, parent):
        # Create stats display
        stats_frame = tk.Frame(parent, bg="white")
        stats_frame.pack(fill=tk.BOTH, expand=True, padx=50, pady=50)
        
        self.stats_label = tk.Label(stats_frame,
                                    text="Loading statistics...",
                                    font=("Segoe UI", 14),
                                    bg="white",
                                    fg="#2c3e50",
                                    justify=tk.LEFT)
        self.stats_label.pack(pady=20)
    
    def load_data(self):
        """Load all data from MongoDB"""
        self.load_students()
        self.load_attendance()
        self.load_stats()
    
    def load_students(self):
        """Load students from MongoDB"""
        # Clear existing data
        for item in self.students_tree.get_children():
            self.students_tree.delete(item)
        
        # Get students
        students = self.mongo.get_all_students()
        
        # Add to treeview
        for idx, student in enumerate(students):
            tag = 'evenrow' if idx % 2 == 0 else 'oddrow'
            self.students_tree.insert("", tk.END,
                                     values=(
                                         student.get('enrollment', 'N/A'),
                                         student.get('name', 'N/A'),
                                         student.get('registered_on', 'N/A'),
                                         student.get('updated_at', 'N/A')
                                     ),
                                     tags=(tag,))
    
    def load_attendance(self):
        """Load attendance records from MongoDB"""
        # Clear existing data
        for item in self.attendance_tree.get_children():
            self.attendance_tree.delete(item)
        
        # Get all attendance records (all dates)
        try:
            all_records = list(self.mongo.attendance_collection.find({}))
            
            idx = 0
            for record in all_records:
                date = record.get('date', 'N/A')
                session_name = record.get('session_name', 'N/A')
                attendees = record.get('attendees', [])
                
                for attendee in attendees:
                    tag = 'evenrow' if idx % 2 == 0 else 'oddrow'
                    self.attendance_tree.insert("", tk.END,
                                               values=(
                                                   date,
                                                   session_name,
                                                   attendee.get('enrollment', 'N/A'),
                                                   attendee.get('name', 'N/A'),
                                                   attendee.get('timestamp', 'N/A')
                                               ),
                                               tags=(tag,))
                    idx += 1
        except Exception as e:
            print(f"Error loading attendance: {e}")
    
    def load_stats(self):
        """Load and display statistics"""
        try:
            total_students = self.mongo.students_collection.count_documents({})
            total_attendance_sessions = self.mongo.attendance_collection.count_documents({})
            
            # Get today's date
            today = datetime.now().strftime("%Y-%m-%d")
            today_sessions = self.mongo.attendance_collection.count_documents({"date": today})
            
            # Count total attendance marks
            total_marks = 0
            for record in self.mongo.attendance_collection.find({}):
                total_marks += len(record.get('attendees', []))
            
            stats_text = f"""
📊 DATABASE STATISTICS
{'='*60}

👥 Total Students Registered: {total_students}

📋 Total Attendance Sessions: {total_attendance_sessions}

📅 Today's Sessions: {today_sessions}

✅ Total Attendance Marks: {total_marks}

🗄️  Database: {self.mongo.db.name}

🔗 Connection: {MONGODB_URI}

{'='*60}
            """
            
            self.stats_label.config(text=stats_text)
        except Exception as e:
            self.stats_label.config(text=f"Error loading stats: {e}")
    
    def sync_from_csv(self):
        """Sync students from CSV to MongoDB"""
        csv_path = "./StudentDetails/studentdetails.csv"
        synced = self.mongo.sync_from_csv(csv_path)
        messagebox.showinfo("Sync Complete", 
                          f"Successfully synced {synced} students from CSV to MongoDB")
        self.load_data()

if __name__ == "__main__":
    from mongodb_integration import MONGODB_URI
    app = DatabaseViewer()
    app.mainloop()
