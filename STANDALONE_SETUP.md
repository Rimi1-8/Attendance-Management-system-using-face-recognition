# Standalone Application Setup Guide

## Recent Fixes (December 7, 2025)

### Issue Fixed
After reorganizing the project structure, the standalone desktop application couldn't find required files and was failing during model training.

### Changes Made

#### 1. **Path References Updated**
All standalone application files now use parent directory references since they're located in the `standalone/` subfolder:

**Files Modified:**
- `standalone/attendance.py` - Main application
- `standalone/automaticAttedance.py` - Attendance marking module
- `standalone/takeImage.py` - Image capture module
- `standalone/show_attendance.py` - Attendance viewer
- `standalone/trainImage.py` - Model training module

**Updated Paths:**
```python
PARENT_DIR = Path(__file__).parent.parent
haarcascade_path = PARENT_DIR / "assets" / "haarcascade_frontalface_default.xml"
trainimage_path = PARENT_DIR / "TrainingImage"
studentdetail_path = PARENT_DIR / "StudentDetails" / "studentdetails.csv"
attendance_path = PARENT_DIR / "Attendance"
```

#### 2. **Asset File Locations**
- Haarcascade XML files: `assets/haarcascade_frontalface_default.xml`
- UI Images: `assets/UI_Image/` (logos, icons)

#### 3. **Data Storage Locations**
- Training Images: `TrainingImage/` (root level)
- Student Details: `StudentDetails/studentdetails.csv` (root level)
- Trained Models: `TrainingImageLabel/Trainner.yml` (root level)
- Attendance Records: `Attendance/` (root level)

**Note:** Data folders remain at root level for backward compatibility with existing data.

## How to Use

### 1. **Register a Student**
```bash
cd standalone
python attendance.py
```
1. Click "Register a new student"
2. Enter Enrollment Number (e.g., 252IT001)
3. Enter Name
4. Click "Take Image"
5. Face camera - 50 images will be captured automatically
6. Press 'q' when done

### 2. **Train the Model**
After registering students:
1. Click "Train Image" button
2. Wait for training to complete
3. Model saved to `TrainingImageLabel/Trainner.yml`
4. Label mapping saved to `TrainingImageLabel/label_map.csv`

### 3. **Take Attendance**
1. Click "Take Attendance"
2. Enter subject name
3. Face the camera
4. Attendance automatically marked
5. CSV saved to `Attendance/<Subject>_<datetime>.csv`

### 4. **View Attendance**
1. Click "View Attendance"
2. Enter subject name
3. View all attendance records in a table

## Troubleshooting

### Training Failed: "No valid training images found"
**Cause:** No student images have been captured yet.

**Solution:**
1. Register at least one student first ("Register a new student")
2. Ensure images are captured successfully (check `TrainingImage/` folder)
3. Try training again

### Camera Error: "Unable to open camera"
**Solutions:**
- Close other applications using the webcam
- Check Windows privacy settings (Settings → Privacy → Camera)
- Try running as administrator
- Verify webcam is connected and working

### FileNotFoundError: haarcascade_frontalface_default.xml
**Solution:**
- Verify file exists at `assets/haarcascade_frontalface_default.xml`
- Do not move or rename the assets folder

### Training Images Not Saved
**Solution:**
- Check write permissions for `TrainingImage/` folder
- Ensure enough disk space
- Verify camera is working during image capture

## Directory Structure Required

```
Attendance-Management-system-using-face-recognition/
├── standalone/
│   ├── attendance.py          # Main application
│   ├── takeImage.py
│   ├── trainImage.py
│   ├── automaticAttedance.py
│   └── show_attendance.py
├── assets/
│   ├── haarcascade_frontalface_default.xml  # Required!
│   └── UI_Image/
│       ├── nitk_logo.png
│       ├── register.png
│       ├── verifyy.png
│       └── attendance.png
├── TrainingImage/             # Student photos stored here
├── TrainingImageLabel/        # Trained model stored here
├── StudentDetails/            # Student CSV records
└── Attendance/                # Attendance CSV files
```

## Technical Details

### Face Recognition Algorithm
- **Method:** LBPH (Local Binary Patterns Histograms)
- **Cascade:** Haar Cascade for face detection
- **Library:** OpenCV `cv2.face.LBPHFaceRecognizer_create()`

### Image Requirements
- **Format:** JPG, PNG, BMP, TIFF
- **Count:** 50 images per student (automatically captured)
- **Storage:** `TrainingImage/<EnrollmentID>_<Name>/`

### Model Training
- **Input:** All images from `TrainingImage/` subfolders
- **Output:** `TrainingImageLabel/Trainner.yml` (trained model)
- **Mapping:** `TrainingImageLabel/label_map.csv` (Enrollment → Label)

## Dependencies

All dependencies are listed in root `requirements.txt`:
```bash
pip install -r requirements.txt
```

Key packages:
- `opencv-contrib-python==4.10.0.84` (includes face recognition module)
- `pillow` (image processing)
- `pyttsx3` (text-to-speech)
- `pandas` (data handling)

## Running from Different Locations

Always run from the `standalone/` directory:
```bash
cd standalone
python attendance.py
```

Or use absolute path:
```bash
python c:\Attendance-Management-system-using-face-recognition\standalone\attendance.py
```

## Integration with Web App

The standalone app uses the same data folders as the web application:
- Training images are shared
- Student details CSV is synchronized
- Attendance records can be viewed in both interfaces

To import standalone attendance to MongoDB:
```bash
python mongodb_tools/import_attendance_to_mongodb.py
```

## Support

If issues persist:
1. Check `TrainingImage/` contains student folders with images
2. Verify `assets/haarcascade_frontalface_default.xml` exists
3. Ensure Python 3.11+ is installed
4. Verify opencv-contrib-python (not opencv-python) is installed
5. Check file permissions for read/write access

For more help, see:
- [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)
- [docs/USER_GUIDE.md](docs/USER_GUIDE.md)
- [docs/FACE_RECOGNITION_TROUBLESHOOTING.md](docs/FACE_RECOGNITION_TROUBLESHOOTING.md)
