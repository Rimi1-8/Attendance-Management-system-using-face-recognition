# 📸 Attendance Management System using Face Recognition

A comprehensive dual-interface attendance management system featuring both a standalone desktop application (Tkinter) and a modern web application (Next.js + Flask), powered by advanced face recognition technology.

![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)
![Next.js](https://img.shields.io/badge/Next.js-15-black.svg)
![MongoDB](https://img.shields.io/badge/MongoDB-8.0-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## ✨ Key Features

### 🖥️ Dual Interface Options
- **Desktop Application**: Standalone Tkinter GUI for offline use
- **Web Application**: Modern responsive web interface with real-time updates

### 🤖 Advanced Face Recognition
- **Desktop**: LBPH (Local Binary Patterns Histograms) algorithm
- **Web**: DeepFace with Facenet512 (512-dimensional embeddings) + MTCNN detector
- **Real-time Recognition**: Automatic attendance via webcam
- **High Accuracy**: Configurable confidence thresholds

### 👥 User Management
- **Student Features**: Self-registration, profile management, attendance history
- **Teacher Dashboard**: Session management, real-time marking, analytics
- **Admin Tools**: Database management, bulk operations, system monitoring

### 📊 Data Management
- **MongoDB Integration**: Cloud-ready NoSQL database
- **CSV Support**: Traditional file-based storage
- **Bidirectional Sync**: CSV ↔️ MongoDB synchronization
- **Export Options**: CSV and Excel reports

### 📧 Communication
- **Email Notifications**: Automated attendance reports
- **Bulk Email**: Send reports to multiple recipients
- **Excel Attachments**: Professional formatted reports

## 🚀 Quick Start

### Prerequisites

```bash
# Required
- Python 3.11 or higher
- Webcam (for face recognition)

# For Web Interface (optional)
- Node.js 18+ 
- MongoDB 8.0+
```

### Installation

1. **Clone the Repository**
   ```bash
   git clone https://github.com/Patelrahul4884/Attendance-Management-system-using-face-recognition.git
   cd Attendance-Management-system-using-face-recognition
   ```

2. **Install Python Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Install Frontend Dependencies** (for web interface)
   ```bash
   cd frontend
   npm install
   cd ..
   ```

4. **Setup MongoDB** (for web interface)
   ```bash
   # Download from https://www.mongodb.com/try/download/community
   # Start MongoDB
   mongod --dbpath /path/to/data
   ```

## 💻 Usage

### 🖥️ Desktop Application

```bash
python standalone/attendance.py
```

**Features:**
- ✅ Register students with photos
- ✅ Train face recognition model
- ✅ Mark attendance automatically
- ✅ View and export records

### 🌐 Web Application

**1. Start MongoDB**
```bash
mongod --dbpath C:\mongodb\data
```

**2. Start Backend** (Port 5000)
```bash
cd backend
python app.py
```

**3. Start Frontend** (Port 3000)
```bash
cd frontend
npm run dev
```

**4. Access Application**
- Open browser: `http://localhost:3000`
- Student Login: `student@example.com` / `student123`
- Teacher Login: `teacher@example.com` / `teacher123`

### 🗄️ MongoDB Tools

**GUI Database Viewer:**
```bash
python mongodb_tools/view_mongodb.py
```

**CLI Database Viewer:**
```bash
python mongodb_tools/show_mongodb_cli.py
```

**Import CSV to MongoDB:**
```bash
python mongodb_tools/import_attendance_to_mongodb.py
```

## 📁 Project Structure

```
Attendance-Management-System/
├── backend/              # Flask REST API
├── frontend/             # Next.js Web App
├── standalone/           # Desktop Application
├── mongodb_tools/        # Database utilities
├── data/                 # Data storage
│   ├── Attendance/       # CSV records
│   ├── StudentDetails/   # Student info
│   ├── TrainingImage/    # Photos
│   └── TrainingImageLabel/ # Trained models
├── assets/               # Static files
└── docs/                 # Documentation
```

See [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) for detailed structure.

## ⚙️ Configuration

### Backend (.env)
```env
MONGODB_URI=mongodb://localhost:27017/
DATABASE_NAME=attendance_system
THRESHOLD=0.6

# Email (optional)
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
EMAIL_ADDRESS=your-email@gmail.com
EMAIL_PASSWORD=your-app-password
```

### Frontend (.env.local)
```env
NEXT_PUBLIC_API_URL=http://localhost:5000
```

## 🛠️ Tech Stack

### Desktop Application
- **Python 3.11** - Core language
- **Tkinter** - GUI framework
- **OpenCV** - Computer vision
- **opencv-contrib-python** - Face recognition (LBPH)
- **PIL/Pillow** - Image processing
- **pyttsx3** - Text-to-speech

### Web Backend
- **Flask** - Web framework
- **Flask-CORS** - Cross-origin support
- **Flask-Bcrypt** - Password hashing
- **DeepFace** - Face recognition
- **MTCNN** - Face detection
- **MongoDB** - NoSQL database
- **PyMongo** - MongoDB driver
- **smtplib** - Email sending

### Web Frontend
- **Next.js 15** - React framework
- **TypeScript** - Type safety
- **Tailwind CSS** - Styling
- **Lucide Icons** - Icon library

## 📊 Features Breakdown

### For Students
- ✅ Self-registration with face capture (5 photos)
- ✅ View personal attendance records
- ✅ Update profile information
- ✅ Track attendance percentage
- ✅ Access on both desktop and web

### For Teachers
- ✅ Create attendance sessions
- ✅ Mark attendance via face recognition
- ✅ Real-time attendance monitoring
- ✅ View all student records
- ✅ Export reports (CSV/Excel)
- ✅ Send email notifications
- ✅ Analytics dashboard

### For Administrators
- ✅ Manage students and teachers
- ✅ Database viewer and editor
- ✅ Sync between CSV and MongoDB
- ✅ System statistics
- ✅ Bulk operations
- ✅ Data import/export

## 📧 Email Setup

For email notifications, you need:
1. Gmail account with 2FA enabled
2. App Password (not regular password)
3. Configure in `backend/.env`

See [docs/EMAIL_SETUP.md](docs/EMAIL_SETUP.md) for detailed instructions.

## 🔒 Security Features

- ✅ Bcrypt password hashing
- ✅ Session-based authentication
- ✅ Input validation and sanitization
- ✅ CORS protection
- ✅ MongoDB injection prevention
- ✅ Secure file handling

## 🐛 Troubleshooting

### Face Recognition Not Working
1. Check webcam connection
2. Ensure good lighting
3. Verify OpenCV installation: `pip install opencv-contrib-python==4.10.0.84`
4. See [docs/FACE_RECOGNITION_TROUBLESHOOTING.md](docs/FACE_RECOGNITION_TROUBLESHOOTING.md)

### MongoDB Connection Issues
1. Verify MongoDB is running: `mongod --version`
2. Check port 27017 is not in use
3. Ensure correct path in `.env`

### Frontend Build Errors
1. Clear cache: `rm -rf frontend/.next frontend/node_modules`
2. Reinstall: `cd frontend && npm install`
3. Check Node.js version: `node -v` (should be 18+)

## 📚 Documentation

- [📖 User Guide](docs/USER_GUIDE.md) - Complete user manual
- [📧 Email Setup](docs/EMAIL_SETUP.md) - Email configuration
- [🔧 Troubleshooting](docs/FACE_RECOGNITION_TROUBLESHOOTING.md) - Common issues
- [🏗️ Project Structure](PROJECT_STRUCTURE.md) - Folder organization
- [❌ Error Report](docs/ERROR_CHECK_REPORT.md) - Known issues & fixes

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Commit changes: `git commit -m 'Add feature'`
4. Push to branch: `git push origin feature-name`
5. Submit a pull request

## 📝 To-Do

- [ ] Add mobile app (React Native)
- [ ] Implement attendance analytics graphs
- [ ] Add multi-language support
- [ ] Integrate cloud storage (AWS S3)
- [ ] Add attendance scheduling
- [ ] Implement leave management
- [ ] Add biometric backup options

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👨‍💻 Author

**Rahul Patel**
- GitHub: [@Patelrahul4884](https://github.com/Patelrahul4884)
- Repository: [Attendance-Management-system-using-face-recognition](https://github.com/Patelrahul4884/Attendance-Management-system-using-face-recognition)

## 🙏 Acknowledgments

- **OpenCV** - Computer vision capabilities
- **DeepFace** - Advanced face recognition
- **Flask & Next.js** - Excellent web frameworks
- **MongoDB** - Robust database solution
- **MTCNN** - Reliable face detection
- **Open Source Community** - Continuous inspiration

## 📞 Support

For support, questions, or feature requests:
- Open an [issue](https://github.com/Patelrahul4884/Attendance-Management-system-using-face-recognition/issues)
- Contact the maintainer
- Check [documentation](docs/)

## ⭐ Star History

If you find this project useful, please consider giving it a star! ⭐

## 📸 Screenshots

*Add screenshots of your application here*

---

**Note**: For optimal face recognition performance:
- Use good lighting conditions
- Keep face clearly visible to webcam
- Maintain consistent distance (2-3 feet)
- Avoid extreme angles or occlusions

**Made with ❤️ using Python, Next.js, and AI**
