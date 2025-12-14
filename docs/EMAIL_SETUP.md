# Email Functionality Setup Guide

## 📧 Email Configuration

The system can automatically send attendance reports to teachers and students via email with Excel attachments.

### Prerequisites

1. **Email Account**: Gmail, Outlook, Yahoo, or any SMTP-enabled email
2. **App Password** (for Gmail): Regular password won't work due to security restrictions

### Step 1: Configure Email Credentials

Create or update `.env` file in the `backend/` folder:

```env
# Email Configuration
SENDER_EMAIL=your_email@gmail.com
SENDER_PASSWORD=your_app_password
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
```

### Step 2: Gmail Setup (Recommended)

1. **Enable 2-Factor Authentication**:
   - Go to https://myaccount.google.com/security
   - Enable 2-Step Verification

2. **Create App Password**:
   - Go to https://myaccount.google.com/apppasswords
   - Select "Mail" and "Windows Computer" (or Other)
   - Click "Generate"
   - Copy the 16-character password
   - Use this password in `SENDER_PASSWORD`

### Step 3: Install Required Packages

```bash
pip install pandas openpyxl
```

### Step 4: How to Use

When ending an attendance session, the system will:

1. Generate an Excel file with:
   - **Attendance Sheet**: Complete list of students with Present/Absent status
   - **Summary Sheet**: Session details and statistics

2. Send emails to:
   - **Teacher**: Attendance report with Excel attachment
   - **Students** (optional): Individual attendance reports

### API Usage

**End Session with Email:**

```javascript
POST /api/attendance/end_session

{
  "session_id": "session_id_here",
  "teacher_email": "teacher@example.com",
  "send_emails": true
}
```

**Response:**

```json
{
  "success": true,
  "statistics": {
    "present_count": 25,
    "absent_count": 5,
    "total_students": 30
  },
  "email_results": {
    "teacher": {
      "sent": true,
      "message": "Email sent successfully"
    },
    "students": {
      "sent": 28,
      "failed": 2,
      "errors": [...]
    }
  }
}
```

### Email Content

**Subject**: `Attendance Report - [Subject] - [Date]`

**Includes**:
- Session details (Date, Subject, Department, Year, Division)
- Attendance summary (Total, Present, Absent, Attendance %)
- Excel attachment with complete attendance data

### Troubleshooting

**Error: "Email authentication failed"**
- Verify App Password is correct
- Ensure 2FA is enabled for Gmail
- Check SENDER_EMAIL format

**Error: "SMTP connection failed"**
- Check internet connection
- Verify SMTP_SERVER and SMTP_PORT
- Some networks block SMTP ports

**Error: "Email credentials not configured"**
- Ensure .env file exists in backend/ folder
- Verify SENDER_EMAIL and SENDER_PASSWORD are set
- Restart backend server after updating .env

### Alternative SMTP Providers

**Outlook/Hotmail:**
```env
SMTP_SERVER=smtp.office365.com
SMTP_PORT=587
```

**Yahoo:**
```env
SMTP_SERVER=smtp.mail.yahoo.com
SMTP_PORT=587
```

**Custom SMTP:**
```env
SMTP_SERVER=your_smtp_server
SMTP_PORT=your_port
```

### Security Notes

- Never commit `.env` file to version control
- Use App Passwords, not regular passwords
- Keep email credentials secure
- `.env` is already in `.gitignore`

## ✅ Verification

To test if email is configured correctly:

1. Start the backend server
2. Create an attendance session
3. Mark some students present
4. End session with `send_emails: true`
5. Check if emails are received

The system will log email sending status in the backend console.
