# Face Recognition Troubleshooting Guide

## ✅ Fixed Issues

### 1. Backend Code Issues - RESOLVED
- **Problem**: Hardcoded MongoDB connection strings prevented proper database access
- **Solution**: Updated `registration.py` to use ModelManager and proper database config
- **Status**: ✅ Fixed - Backend restarted with corrected code

### 2. Model Loading - VERIFIED WORKING
- **Check**: Models status endpoint returns `{"models_ready": true}`
- **Status**: ✅ Working - MTCNN detector and DeepFace Facenet512 loaded

### 3. Backend Server - RUNNING
- **Status**: ✅ Running on port 5000
- **Models**: Face detection and recognition models initialized

### 4. Frontend Server - RUNNING
- **Status**: ✅ Running on port 3000
- **URL**: http://localhost:3000

## 🔍 Current Status

### What's Working:
1. ✅ Backend API responding
2. ✅ Frontend accessible
3. ✅ MongoDB running (port 27017)
4. ✅ Face recognition models loaded
5. ✅ Camera access properly implemented in frontend

### What to Test:

#### Test 1: Register a New Student
1. Go to http://localhost:3000
2. Login as teacher or navigate to student registration
3. Fill in student details:
   - Student ID (e.g., `252IT001`)
   - Name
   - Email
   - Department
   - Year
4. Click "Capture Photos"
5. Allow camera access when prompted
6. Take 3-5 clear photos:
   - Face the camera directly
   - Good lighting
   - Different angles (front, slight left, slight right)
7. Submit registration

**Expected Result**: "Student registered successfully"

#### Test 2: Face Recognition (Demo Session)
1. After registering a student, go to Demo Session
2. Click "Start Session"
3. Allow camera access
4. Face the camera
5. Wait 1-2 seconds for recognition

**Expected Result**: 
- Green box around recognized face
- Student ID and name displayed
- Confidence score shown

## 🐛 Possible Issues & Solutions

### Issue 1: "No face detected"
**Causes:**
- Poor lighting
- Face too far from camera
- Camera angle too steep
- Face partially obscured

**Solutions:**
- Ensure good front lighting
- Move closer to camera (30-60 cm)
- Face camera directly
- Remove glasses/hat if recognition fails
- Try different camera if available

### Issue 2: "Face not recognized" (red box)
**Causes:**
- Student not registered yet
- Photos taken during registration were poor quality
- Lighting conditions very different from registration
- Face angle too different from registration photos

**Solutions:**
1. Verify student is registered in database
2. Re-register with better quality photos:
   - Multiple angles
   - Good lighting
   - Clear, unobstructed face
3. Use consistent lighting conditions

### Issue 3: Camera permission denied
**Solution:**
1. In browser, click the lock icon in address bar
2. Go to Site settings
3. Allow Camera access
4. Refresh page

### Issue 4: "Models not ready"
**Solution:**
- Wait 10-15 seconds after backend starts
- Check backend terminal for "Models ready" message
- If not appearing after 30 seconds, restart backend

## 📊 Detection Parameters (Now Optimized)

The following parameters have been adjusted for better detection:

```python
# Face Detection Threshold
confidence_threshold = 0.85  # Lowered from 0.9 for better detection

# Minimum Face Size
min_face_size = 40x40 pixels  # Lowered from 50x50

# Recognition Threshold
recognition_threshold = 0.4  # Cosine similarity (lower = more strict)
```

## 🔧 Advanced Troubleshooting

### Check Backend Logs
Look at the PowerShell window running the backend for errors like:
- `No face detected` - Quality issue
- `Multiple faces detected` - Ensure only one person in frame
- `Failed to extract embeddings` - Model issue, restart backend
- `Database error` - MongoDB connection issue

### Test Recognition Endpoint Manually
Open a new PowerShell window and run:
```powershell
# Test if models are ready
Invoke-WebRequest -Uri http://127.0.0.1:5000/api/demo/models/status -Method GET
# Should return: {"models_ready": true}
```

### Check MongoDB Connection
```powershell
# Check if MongoDB is running
Get-Process | Where-Object {$_.Name -eq "mongod"}

# Test connection
Test-NetConnection -ComputerName localhost -Port 27017
```

### Restart All Services
If issues persist:

1. **Stop all services:**
```powershell
# Stop backend
Get-Process python | Stop-Process -Force

# Stop frontend
Get-Process node | Stop-Process -Force

# Stop MongoDB
Get-Process mongod | Stop-Process -Force
```

2. **Start MongoDB:**
```powershell
cd C:\mongodb\bin
Start-Process .\mongod.exe -ArgumentList "--dbpath C:\mongodb\data" -WindowStyle Normal
```

3. **Start Backend:**
```powershell
cd C:\Attendance-Management-system-using-face-recognition\backend
python app.py
```

4. **Start Frontend:**
```powershell
cd C:\Attendance-Management-system-using-face-recognition\frontend
npm run dev
```

## 📸 Best Practices for Face Recognition

### During Registration:
1. **Take 3-5 photos minimum**
2. **Vary angles**: front, slight left, slight right
3. **Good lighting**: Face should be well-lit, avoid shadows
4. **Clear face**: Remove sunglasses, avoid hats
5. **Neutral expression** in at least one photo
6. **Distance**: 40-80 cm from camera

### During Recognition:
1. **Face camera directly**
2. **Stay still** for 1-2 seconds
3. **Same lighting conditions** as registration if possible
4. **Remove obstructions** (mask, scarf, etc.)
5. **Be patient**: Recognition takes 1-2 seconds

## ✅ Verification Checklist

Before reporting issues, verify:

- [ ] Backend running (port 5000 accessible)
- [ ] Frontend running (port 3000 accessible)
- [ ] MongoDB running (port 27017)
- [ ] Models loaded (check /api/demo/models/status)
- [ ] Camera permission granted in browser
- [ ] At least one student registered with good photos
- [ ] Good lighting conditions
- [ ] Face clearly visible and unobstructed

## 🎯 Expected Performance

- **Face Detection**: 0.2-0.5 seconds
- **Face Recognition**: 1-2 seconds per face
- **Registration**: 3-5 seconds for 5 photos
- **Detection Rate**: 95%+ with good lighting and clear face
- **Recognition Accuracy**: 90%+ for registered users with quality photos

## 📞 Still Having Issues?

Check the backend PowerShell window for specific error messages and consult this guide's "Possible Issues" section.
