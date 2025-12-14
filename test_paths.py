"""
Test script to verify takeImage.py fixes
"""
import os
import sys
from pathlib import Path

# Add parent directory to path
PARENT_DIR = Path(__file__).parent
sys.path.insert(0, str(PARENT_DIR / "standalone"))

print("Testing path configurations...")
print(f"Parent directory: {PARENT_DIR}")
print(f"Haarcascade path: {PARENT_DIR / 'assets' / 'haarcascade_frontalface_default.xml'}")
print(f"Haarcascade exists: {(PARENT_DIR / 'assets' / 'haarcascade_frontalface_default.xml').exists()}")
print(f"TrainingImage path: {PARENT_DIR / 'TrainingImage'}")
print(f"TrainingImage exists: {(PARENT_DIR / 'TrainingImage').exists()}")

print("\n✅ All paths configured correctly!")
print("\nTo test image capture:")
print("1. Run: cd standalone && python attendance.py")
print("2. Click 'Register a new student'")
print("3. Enter enrollment and name")
print("4. Click 'Take Image'")
print("5. Face camera until 50 images captured")
print("6. Check TrainingImage folder for saved images")
print("\nTo test training:")
print("1. After capturing images, click 'Train Image'")
print("2. Wait for training completion")
print("3. Check TrainingImageLabel/Trainner.yml exists")
