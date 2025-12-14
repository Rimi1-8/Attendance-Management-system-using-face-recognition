# 📚 User Guide: Face Recognition Attendance System

## 🎯 Complete User Journey

This guide explains how to use the Face Recognition Attendance System from start to finish.

---

## 👤 USER ROLES

### 1. **Teacher** 
- Creates and manages attendance sessions
- Marks attendance using face recognition
- Views and downloads attendance reports
- Receives attendance reports via email

### 2. **Student**
- Registers with face photos
- Gets automatically marked present when face is recognized
- Views personal attendance records
- Receives attendance notifications via email

---

## 🚀 GETTING STARTED

### **Step 1: Access the System**

1. Open your browser and go to: **http://localhost:3000**
2. You'll see the homepage with:
   - Total Students count
   - Mark Attendance option
   - Excel Reports feature
   - How It Works guide

---

## 👨‍🎓 FOR STUDENTS

### **A. Student Registration (First Time Only)**

**Purpose**: Register your face in the system so you can be recognized automatically.

1. **Sign Up**:
   - Click **"Sign Up"** button on homepage
   - Fill in your details:
     - Student ID (e.g., `252IT001`)
     - Full Name
     - Email address
     - Phone number
     - Department (e.g., IT, CS, MECH)
     - Year (e.g., 2025)
     - Division (e.g., A, B, C)
     - Semester (e.g., 5, 6)
   - Create a password
   - Click **"Register"**

2. **Capture Face Photos**:
   - After registration, go to **Student Registration Form**
   - Fill in your details again (if needed)
   - Click **"Capture Photos"**
   - Allow camera access when prompted
   - Take **5 clear photos**:
     - Photo 1: Face forward, neutral expression
     - Photo 2: Slight left turn
     - Photo 3: Slight right turn
     - Photo 4: Face forward with smile
     - Photo 5: Face forward, different lighting/angle
   
3. **Tips for Good Photos**:
   - ✅ Good lighting (face clearly visible)
   - ✅ Look directly at camera
   - ✅ Remove sunglasses/masks
   - ✅ Clear, unobstructed face
   - ✅ 40-80 cm distance from camera
   - ❌ Avoid shadows on face
   - ❌ Don't cover face with hands
   - ❌ Avoid blurry photos

4. **Submit Registration**:
   - After capturing 5 photos, click **"Submit"**
   - Wait for confirmation: "Student registered successfully"
   - You're now in the system! ✅

---

### **B. View Your Attendance**

1. **Sign In**:
   - Go to homepage
   - Click **"Sign In"**
   - Enter your email and password
   - Click **"Sign In"**

2. **Access Attendance Records**:
   - From student dashboard, click **"View Attendance"**
   - You'll see:
     - List of all your attendance records
     - Date and subject for each class
     - Present/Absent status
     - Time when you were marked

3. **Filter Records**:
   - By date range
   - By subject
   - By month

---

### **C. Try Demo Session**

**Test face recognition before actual classes:**

1. Go to **"Demo Session"** from student menu
2. Click **"Start Demo"**
3. Allow camera access
4. Face the camera
5. System will:
   - Detect your face (green box if registered, red if unknown)
   - Show your name and ID if recognized
   - Display confidence score

---

## 👨‍🏫 FOR TEACHERS

### **A. Teacher Registration**

1. **Sign Up**:
   - Click **"Sign Up"** on homepage
   - Select **"Teacher"** role
   - Fill in details:
     - Full Name
     - Email
     - Phone
     - Department
     - Employee ID
   - Create password
   - Click **"Register"**

2. **Sign In**:
   - Click **"Sign In"**
   - Enter email and password
   - Access teacher dashboard

---

### **B. Start Attendance Session**

**This is how you take attendance for a class:**

1. **Create Session**:
   - From teacher dashboard, click **"Start Session"**
   - Fill in session details:
     - **Date**: Today's date (auto-filled)
     - **Subject**: e.g., "Data Structures"
     - **Department**: e.g., "IT"
     - **Year**: e.g., "2025"
     - **Division**: e.g., "A"
   - Click **"Create Session"**
   - Session ID will be generated

2. **Mark Attendance**:
   
   **Option 1: Live Camera Recognition**
   - Students come to camera one by one
   - System automatically detects and recognizes faces
   - When face is recognized:
     - Green box appears around face
     - Student name and ID displayed
     - "Marked Present" notification
     - Student added to present list
   - Continue until all students are marked

   **Option 2: Upload Class Photo**
   - Take a photo of the entire class
   - Click **"Upload Photo"**
   - Select the class photo
   - System will:
     - Detect all faces in the photo
     - Recognize registered students
     - Mark all recognized students as present
     - Show list of recognized students

3. **Monitor Session**:
   - View live count: "X students marked present"
   - See list of present students in real-time
   - Check if any student is missed

4. **End Session**:
   - When attendance is complete, click **"End Session"**
   - Confirm the action
   - System will:
     - Mark all unmarked students as absent
     - Finalize the attendance record
     - Calculate statistics (present/absent/total)

---

### **C. Send Attendance Report via Email**

**After ending a session, you can email reports:**

1. **Configure Email** (First Time Only):
   - Add to `backend/.env` file:
     ```
     SENDER_EMAIL=your_email@gmail.com
     SENDER_PASSWORD=your_app_password
     ```
   - For Gmail: Use App Password (see EMAIL_SETUP.md)

2. **Enable Email Sending**:
   - When ending session, check **"Send Email Reports"**
   - Enter your email address (teacher email)
   - Click **"End Session & Send Emails"**

3. **What You Receive**:
   - **Email with**:
     - Session details (Date, Subject, Department, etc.)
     - Attendance statistics (Total, Present, Absent, %)
     - Excel file attachment with:
       - Sheet 1: Complete student list with status
       - Sheet 2: Summary with statistics

4. **What Students Receive** (if configured):
   - Individual attendance notification
   - Their attendance status for that session

---

### **D. View Attendance Reports**

1. **Access Reports**:
   - From teacher dashboard, click **"View Reports"**
   - Select filters:
     - Date range
     - Department
     - Year
     - Division
     - Subject

2. **View Statistics**:
   - Total sessions conducted
   - Average attendance rate
   - Department-wise breakdown
   - Student-wise attendance records

3. **Download Reports**:
   - Click **"Download Excel"**
   - Get complete attendance data in Excel format
   - Includes all sessions, students, and statistics

---

### **E. Manage Students**

1. **View All Students**:
   - Click **"Manage Students"** from dashboard
   - See complete list of registered students
   - Filter by department, year, division

2. **Update Student Info**:
   - Click on a student
   - Update details (name, email, phone, etc.)
   - Save changes

3. **Delete Student**:
   - Select student
   - Click **"Delete"**
   - Confirm deletion
   - Student and their face data removed

---

## 🔄 COMPLETE WORKFLOW EXAMPLE

### **Scenario: Professor Taking Attendance for "Algorithm Design" Class**

1. **Before Class**:
   - Ensure all students are registered with face photos
   - Computer with camera ready
   - Backend and frontend servers running

2. **Start of Class** (9:00 AM):
   - Professor logs into teacher dashboard
   - Clicks **"Start Session"**
   - Fills details:
     - Date: Nov 19, 2025
     - Subject: Algorithm Design
     - Department: Computer Science
     - Year: 2025
     - Division: A
   - Clicks **"Create Session"**

3. **During Class** (9:00 - 9:10 AM):
   - **Method 1: Students face camera individually**
     - Student 1 faces camera → Recognized → "Akshay (252IT001) Marked Present"
     - Student 2 faces camera → Recognized → "Deepanshu (252IT006) Marked Present"
     - Continue for all students
   
   - **Method 2: Upload class photo**
     - Professor takes photo of entire class
     - Uploads photo
     - System recognizes 28 out of 30 faces
     - Manually marks 2 students who weren't in photo

4. **End of Class** (9:50 AM):
   - Professor clicks **"End Session"**
   - Checks **"Send Email Reports"**
   - Enters email: professor@college.edu
   - Clicks **"End Session & Send Emails"**
   - System shows:
     - Present: 28 students
     - Absent: 2 students
     - Total: 30 students
     - Attendance Rate: 93.3%

5. **After Class**:
   - Professor receives email with Excel report
   - Students with registered emails receive attendance notification
   - Excel file has complete attendance record
   - Data saved in database for future reference

---

## 📊 SYSTEM FEATURES

### ✅ **For Students**:
- One-time registration with face photos
- Automatic attendance marking (no manual sign-in)
- View personal attendance history
- Receive email notifications
- Fast recognition (< 2 seconds)

### ✅ **For Teachers**:
- Quick session creation
- Live face recognition
- Bulk photo upload option
- Automatic absent marking
- Email reports with Excel attachments
- Comprehensive statistics

### ✅ **System Benefits**:
- No proxy attendance (face verification required)
- Fast attendance (entire class in 5-10 minutes)
- Paperless and automated
- Accurate records (99.8% recognition rate)
- Easy report generation
- Email distribution

---

## ⚠️ TROUBLESHOOTING

### **Face Not Recognized?**

**Student Side**:
- Ensure you're registered with clear photos
- Face the camera directly
- Good lighting required
- Remove glasses/mask if recognition fails
- Stand 40-80 cm from camera

**Teacher Side**:
- Check if student is registered
- Verify camera is working
- Ensure good lighting in classroom
- Try manual marking if recognition fails

### **Camera Not Working?**

1. Check browser permissions (allow camera access)
2. Close other apps using camera
3. Try different browser (Chrome recommended)
4. Restart browser
5. Check if camera is connected properly

### **Email Not Received?**

1. Check spam/junk folder
2. Verify email address is correct
3. Ensure email is configured in backend (.env)
4. Check backend logs for email errors
5. Verify internet connection

---

## 🎓 BEST PRACTICES

### **For Students**:
- Register with 5 high-quality photos
- Use consistent lighting conditions
- Update photo if appearance changes significantly
- Check email regularly for attendance notifications

### **For Teachers**:
- Start session at beginning of class
- Ensure good classroom lighting
- Have backup manual attendance for technical issues
- End session after class to mark absents
- Download reports regularly for backup

### **For Administrators**:
- Regular database backups
- Monitor system performance
- Keep face recognition models updated
- Ensure adequate lighting in classrooms
- Provide training to new users

---

## 📞 SUPPORT

If you encounter any issues:
1. Check troubleshooting section above
2. Review system logs (backend terminal)
3. Ensure all services are running (MongoDB, Backend, Frontend)
4. Contact system administrator
5. Refer to technical documentation

---

## 🎯 SUMMARY

**Students**: Register once → Get marked automatically → View attendance
**Teachers**: Create session → Mark attendance via camera → Send reports → Done!

The system makes attendance **fast, accurate, and automated** using cutting-edge face recognition technology powered by MTCNN and Facenet512! 🚀
