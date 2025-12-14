import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import os
import logging
from datetime import datetime
import pandas as pd
from io import BytesIO
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

logger = logging.getLogger(__name__)

class EmailService:
    def __init__(self):
        # Email configuration from environment variables
        self.smtp_server = os.getenv("SMTP_SERVER", "smtp.gmail.com")
        self.smtp_port = int(os.getenv("SMTP_PORT", "587"))
        self.sender_email = os.getenv("SENDER_EMAIL", "")
        self.sender_password = os.getenv("SENDER_PASSWORD", "")
        
    def create_attendance_excel(self, attendance_data):
        """Create Excel file from attendance data"""
        try:
            # Prepare data for DataFrame
            df_data = []
            for student in attendance_data.get("students", []):
                df_data.append({
                    "Student ID": student.get("student_id", "N/A"),
                    "Student Name": student.get("student_name", "N/A"),
                    "Status": "Present" if student.get("present") else "Absent",
                    "Marked At": student.get("marked_at", "N/A") if student.get("present") else "N/A"
                })
            
            # Create DataFrame
            df = pd.DataFrame(df_data)
            
            # Create Excel file in memory
            excel_buffer = BytesIO()
            with pd.ExcelWriter(excel_buffer, engine='openpyxl') as writer:
                df.to_excel(writer, sheet_name='Attendance', index=False)
                
                # Add summary sheet
                summary_data = {
                    "Metric": ["Date", "Subject", "Department", "Year", "Division", "Total Students", "Present", "Absent"],
                    "Value": [
                        attendance_data.get("date", "N/A"),
                        attendance_data.get("subject", "N/A"),
                        attendance_data.get("department", "N/A"),
                        attendance_data.get("year", "N/A"),
                        attendance_data.get("division", "N/A"),
                        len(attendance_data.get("students", [])),
                        sum(1 for s in attendance_data.get("students", []) if s.get("present")),
                        sum(1 for s in attendance_data.get("students", []) if not s.get("present"))
                    ]
                }
                summary_df = pd.DataFrame(summary_data)
                summary_df.to_excel(writer, sheet_name='Summary', index=False)
            
            excel_buffer.seek(0)
            return excel_buffer.getvalue()
        
        except Exception as e:
            logger.error(f"Error creating Excel file: {e}")
            return None
    
    def send_attendance_email(self, recipient_email, recipient_name, attendance_data, recipient_type="teacher"):
        """Send attendance report via email"""
        try:
            if not self.sender_email or not self.sender_password:
                logger.error("Email credentials not configured")
                return False, "Email credentials not configured. Please set SENDER_EMAIL and SENDER_PASSWORD in .env file"
            
            # Create message
            msg = MIMEMultipart()
            msg['From'] = self.sender_email
            msg['To'] = recipient_email
            msg['Subject'] = f"Attendance Report - {attendance_data.get('subject', 'N/A')} - {attendance_data.get('date', 'N/A')}"
            
            # Email body
            present_count = sum(1 for s in attendance_data.get("students", []) if s.get("present"))
            total_count = len(attendance_data.get("students", []))
            absent_count = total_count - present_count
            
            body = f"""
            <html>
            <head>
                <style>
                    body {{ font-family: Arial, sans-serif; }}
                    .header {{ background-color: #0d6efd; color: white; padding: 20px; text-align: center; }}
                    .content {{ padding: 20px; }}
                    .stats {{ background-color: #f8f9fa; padding: 15px; border-radius: 5px; margin: 15px 0; }}
                    .stats-row {{ display: flex; justify-content: space-between; margin: 10px 0; }}
                    .footer {{ text-align: center; color: #6c757d; padding: 20px; font-size: 12px; }}
                </style>
            </head>
            <body>
                <div class="header">
                    <h2>📊 Attendance Report</h2>
                </div>
                <div class="content">
                    <p>Dear {recipient_name},</p>
                    <p>Please find attached the attendance report for the following session:</p>
                    
                    <div class="stats">
                        <h3>Session Details:</h3>
                        <div class="stats-row"><strong>Date:</strong> <span>{attendance_data.get('date', 'N/A')}</span></div>
                        <div class="stats-row"><strong>Subject:</strong> <span>{attendance_data.get('subject', 'N/A')}</span></div>
                        <div class="stats-row"><strong>Department:</strong> <span>{attendance_data.get('department', 'N/A')}</span></div>
                        <div class="stats-row"><strong>Year:</strong> <span>{attendance_data.get('year', 'N/A')}</span></div>
                        <div class="stats-row"><strong>Division:</strong> <span>{attendance_data.get('division', 'N/A')}</span></div>
                    </div>
                    
                    <div class="stats">
                        <h3>Attendance Summary:</h3>
                        <div class="stats-row"><strong>Total Students:</strong> <span>{total_count}</span></div>
                        <div class="stats-row"><strong>Present:</strong> <span style="color: green;">{present_count}</span></div>
                        <div class="stats-row"><strong>Absent:</strong> <span style="color: red;">{absent_count}</span></div>
                        <div class="stats-row"><strong>Attendance Rate:</strong> <span>{round((present_count/total_count*100) if total_count > 0 else 0, 2)}%</span></div>
                    </div>
                    
                    <p>The detailed attendance report is attached as an Excel file.</p>
                    <p>Best regards,<br>Face Recognition Attendance System</p>
                </div>
                <div class="footer">
                    <p>© 2025 Face Recognition Attendance System | Automated Email</p>
                </div>
            </body>
            </html>
            """
            
            msg.attach(MIMEText(body, 'html'))
            
            # Create and attach Excel file
            excel_data = self.create_attendance_excel(attendance_data)
            if excel_data:
                filename = f"Attendance_{attendance_data.get('subject', 'Report')}_{attendance_data.get('date', datetime.now().strftime('%Y%m%d'))}.xlsx"
                
                part = MIMEBase('application', 'vnd.openxmlformats-officedocument.spreadsheetml.sheet')
                part.set_payload(excel_data)
                encoders.encode_base64(part)
                part.add_header('Content-Disposition', f'attachment; filename={filename}')
                msg.attach(part)
            
            # Send email
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.sender_email, self.sender_password)
                server.send_message(msg)
            
            logger.info(f"Attendance email sent successfully to {recipient_email}")
            return True, "Email sent successfully"
        
        except smtplib.SMTPAuthenticationError:
            logger.error("SMTP Authentication failed. Please check email credentials.")
            return False, "Email authentication failed. Please check your email credentials."
        except Exception as e:
            logger.error(f"Error sending email to {recipient_email}: {e}")
            return False, f"Error sending email: {str(e)}"
    
    def send_bulk_attendance_emails(self, teacher_email, student_emails, attendance_data):
        """Send attendance report to teacher and all students"""
        results = {
            "teacher": {"sent": False, "message": ""},
            "students": {"sent": 0, "failed": 0, "errors": []}
        }
        
        # Send to teacher
        if teacher_email:
            success, message = self.send_attendance_email(
                teacher_email, 
                "Teacher", 
                attendance_data, 
                recipient_type="teacher"
            )
            results["teacher"]["sent"] = success
            results["teacher"]["message"] = message
        
        # Send to students
        for student in attendance_data.get("students", []):
            student_email = student.get("email")
            if student_email:
                success, message = self.send_attendance_email(
                    student_email,
                    student.get("student_name", "Student"),
                    attendance_data,
                    recipient_type="student"
                )
                if success:
                    results["students"]["sent"] += 1
                else:
                    results["students"]["failed"] += 1
                    results["students"]["errors"].append({
                        "student": student.get("student_name"),
                        "email": student_email,
                        "error": message
                    })
        
        return results

# Global email service instance
email_service = EmailService()
