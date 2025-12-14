# Attendance Management System - Project Structure

## 📂 Directory Organization

```
Attendance-Management-System/
│
├── backend/                    # Flask REST API Backend
│   ├── app.py                 # Main application entry
│   ├── auth/                  # Authentication & authorization
│   ├── student/               # Student routes & features
│   ├── teacher/               # Teacher dashboard & attendance
│   ├── utils/                 # Helper utilities
│   ├── requirements.txt       # Backend dependencies
│   └── .env.example           # Environment variables template
│
├── frontend/                   # Next.js Web Frontend
│   ├── app/                   # App router pages
│   ├── components/            # React components
│   ├── lib/                   # Utilities & API config
│   ├── public/                # Static assets
│   ├── types/                 # TypeScript definitions
│   ├── package.json           # Node dependencies
│   └── next.config.ts         # Next.js configuration
│
├── standalone/                 # Desktop Application (Tkinter)
│   ├── attendance.py          # Main GUI dashboard
│   ├── takeImage.py           # Student photo capture
│   ├── trainImage.py          # Train LBPH model
│   ├── automaticAttedance.py  # Auto attendance marking
│   ├── show_attendance.py     # View attendance records
│   └── takemanually.py        # Manual attendance entry
│
├── mongodb_tools/             # MongoDB Integration Scripts
│   ├── mongodb_integration.py # Database manager class
│   ├── view_mongodb.py        # GUI database viewer
│   ├── show_mongodb_cli.py    # CLI database viewer
│   └── import_attendance_to_mongodb.py  # CSV to MongoDB importer
│
├── data/                      # Application Data Storage
│   ├── Attendance/            # Attendance CSV files by subject
│   │   ├── .gitkeep
│   │   ├── Algo/
│   │   ├── DBMS/
│   │   └── MIR/
│   ├── StudentDetails/        # Student information CSV
│   │   ├── .gitkeep
│   │   └── studentdetails.csv
│   ├── TrainingImage/         # Student training photos
│   │   ├── .gitkeep
│   │   └── [StudentID_Name]/
│   └── TrainingImageLabel/    # Trained models
│       ├── .gitkeep
│       ├── Trainner.yml       # LBPH model
│       └── label_map.csv      # ID to label mapping
│
├── assets/                    # Static Assets
│   ├── UI_Image/              # UI graphics and images
│   ├── haarcascade_frontalface_default.xml
│   ├── haarcascade_frontalface_alt.xml
│   └── AMS.ico               # Application icon
│
├── docs/                      # Documentation
│   ├── USER_GUIDE.md          # Complete user manual
│   ├── EMAIL_SETUP.md         # Email configuration guide
│   ├── FACE_RECOGNITION_TROUBLESHOOTING.md
│   └── ERROR_CHECK_REPORT.md  # Known issues & fixes
│
├── .git/                      # Git repository
├── .gitignore                 # Git ignore patterns
├── requirements.txt           # Python dependencies (all)
└── README.md                  # Project overview
```

## 🔑 Key Files

### Configuration Files
- `backend/.env` - Backend environment variables (MongoDB, email, etc.)
- `frontend/.env.local` - Frontend API endpoint configuration
- `requirements.txt` - Python dependencies for entire project
- `backend/requirements.txt` - Backend-specific dependencies
- `frontend/package.json` - Frontend Node.js dependencies

### Entry Points
- `standalone/attendance.py` - Launch desktop application
- `backend/app.py` - Start Flask API server (port 5000)
- `frontend/package.json` - Frontend dev server (port 3000)
- `mongodb_tools/view_mongodb.py` - MongoDB GUI viewer

### Data Files
- `data/StudentDetails/studentdetails.csv` - Student registry
- `data/TrainingImageLabel/Trainner.yml` - Trained LBPH model
- `data/Attendance/*/*.csv` - Attendance records by session
- MongoDB collections: `students`, `attendance_records`, `auth_users`, `auth_teachers`

## 📝 Notes

- All data folders contain `.gitkeep` files to preserve structure
- User data (photos, CSV records, trained models) are gitignored
- Frontend uses absolute imports with `@/` prefix
- Backend uses Blueprint architecture for modularity
- MongoDB tools can sync between CSV and database

## 🚀 Quick Commands

```bash
# Desktop App
python standalone/attendance.py

# Web Backend
cd backend && python app.py

# Web Frontend
cd frontend && npm run dev

# MongoDB Viewer
python mongodb_tools/view_mongodb.py

# Import CSV to MongoDB
python mongodb_tools/import_attendance_to_mongodb.py
```
