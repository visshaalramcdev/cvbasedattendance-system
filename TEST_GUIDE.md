# Testing Guide for Smart Attendance System

## Pre-Testing Checklist

### 1. Verify Dependencies Installation

First, make sure all required packages are installed:

```bash
pip install -r requirements.txt
```

Or install individually:
```bash
pip install opencv-python opencv-contrib-python numpy pandas
```

**Verify installation:**
```bash
python -c "import cv2; import numpy; import pandas; print('All dependencies OK!')"
```

### 2. Check Webcam Access

Make sure your webcam is:
- Connected and working
- Not being used by another application
- Accessible by Python

**Quick test:**
```bash
python -c "import cv2; cap = cv2.VideoCapture(0); print('Webcam OK!' if cap.isOpened() else 'Webcam ERROR'); cap.release()"
```

---

## Step-by-Step Testing

### **TEST 1: Face Registration** ✅

**Purpose:** Verify that face capture works correctly

**Steps:**
1. Open terminal in the project directory
2. Run registration for a test student:
   ```bash
   python face_register.py 001 TestUser 20
   ```
   (Using 20 samples for quick testing instead of 50)

3. **What to check:**
   - ✅ Webcam window opens
   - ✅ Face detection shows green rectangle around your face
   - ✅ Sample counter increases (Samples: 1/20, 2/20, etc.)
   - ✅ Images are saved to `datasets/001_TestUser/` folder
   - ✅ After 20 samples (or pressing 'q'), window closes
   - ✅ Console shows: `[INFO] Collected X face samples...`

4. **Verify files created:**
   ```bash
   dir datasets\001_TestUser
   ```
   You should see files like: `001_1.jpg`, `001_2.jpg`, etc.

**Expected Result:** ✅ Folder created with 20 face images

---

### **TEST 2: Train Model** ✅

**Purpose:** Verify that training works with captured images

**Steps:**
1. After registering at least one student, run:
   ```bash
   python train_model.py
   ```

2. **What to check:**
   - ✅ No error messages
   - ✅ Console shows: `[INFO] Training complete. Model saved to trainer/trainer.yml`
   - ✅ Console shows: `[INFO] Label map saved.`
   - ✅ Files created:
     - `trainer/trainer.yml` (model file)
     - `trainer/label_map.json` (label mapping)

3. **Verify files:**
   ```bash
   dir trainer
   ```
   Should show both files.

**Expected Result:** ✅ Model trained and saved successfully

---

### **TEST 3: Face Recognition & Attendance** ✅

**Purpose:** Verify recognition works and attendance is marked

**Steps:**
1. Run the recognition script:
   ```bash
   python recognize_attendance.py
   ```

2. **What to check:**
   - ✅ Webcam window opens
   - ✅ Face detection works (rectangles appear around faces)
   - ✅ When you (registered person) appear:
     - ✅ Green rectangle around face
     - ✅ Your name displayed above face
     - ✅ Confidence score shown
     - ✅ Console prints: `[ATTENDANCE] Marked TestUser (001) at HH:MM:SS`
   - ✅ When unknown person appears:
     - ✅ Red rectangle around face
     - ✅ "Unknown" text displayed

3. **Check attendance file:**
   - Wait a few seconds after recognition
   - Check `attendance/YYYY-MM-DD.csv` (today's date)
   - File should contain:
     ```csv
     ID,Name,Date,Time
     001,TestUser,2024-01-15,14:30:25
     ```

4. **Test duplicate prevention:**
   - Stay in front of camera for 10+ seconds
   - Check console - should only print attendance message ONCE
   - Check CSV file - should only have ONE entry per person per day

5. Press 'q' to quit

**Expected Result:** ✅ Recognition works, attendance marked once per person per day

---

## Complete End-to-End Test

### Full Workflow Test:

1. **Register Student 1:**
   ```bash
   python face_register.py 001 Alice 30
   ```
   - Capture 30 samples
   - Verify `datasets/001_Alice/` created

2. **Register Student 2:**
   ```bash
   python face_register.py 002 Bob 30
   ```
   - Capture 30 samples
   - Verify `datasets/002_Bob/` created

3. **Train Model:**
   ```bash
   python train_model.py
   ```
   - Should train on both students
   - Verify `trainer/trainer.yml` and `trainer/label_map.json` created

4. **Test Recognition:**
   ```bash
   python recognize_attendance.py
   ```
   - Have Alice stand in front of camera
   - Should recognize and mark attendance
   - Have Bob stand in front of camera
   - Should recognize and mark attendance
   - Check `attendance/YYYY-MM-DD.csv` - should have both entries

5. **Verify CSV:**
   ```bash
   type attendance\YYYY-MM-DD.csv
   ```
   Should show:
   ```csv
   ID,Name,Date,Time
   001,Alice,2024-01-15,14:30:25
   002,Bob,2024-01-15,14:31:10
   ```

---

## Troubleshooting Tests

### If face registration fails:

**Test webcam:**
```bash
python -c "import cv2; cap = cv2.VideoCapture(0); ret, frame = cap.read(); print('OK' if ret else 'FAIL'); cap.release()"
```

**Test face detection:**
```bash
python -c "import cv2; cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'); print('Cascade OK' if cascade else 'Cascade FAIL')"
```

### If training fails:

**Check if images exist:**
```bash
python -c "import os; print('Images found:', len([f for r,d,files in os.walk('datasets') for f in files if f.endswith('.jpg')]))"
```

### If recognition fails:

**Check if model exists:**
```bash
python -c "import os; print('Model exists:', os.path.exists('trainer/trainer.yml'))"
```

**Check label map:**
```bash
python -c "import json; f=open('trainer/label_map.json'); print(json.load(f)); f.close()"
```

---

## Quick Test Script

Run this to verify everything is set up:

```bash
python check_setup.py
```

(We'll create this script next)

---

## Success Criteria

✅ All tests pass if:
1. Face registration captures images successfully
2. Training completes without errors
3. Recognition identifies registered faces
4. Attendance CSV is created with correct format
5. Duplicate entries are prevented (one per person per day)
6. Unknown faces show as "Unknown"

---

## Performance Tips

- **Better recognition:** Use 50-100 samples per person
- **Faster testing:** Use 20-30 samples per person
- **Lighting:** Ensure consistent lighting between registration and recognition
- **Distance:** Stay at similar distance from camera during both phases
- **Confidence:** Adjust threshold in `recognize_attendance.py` if needed (line 110)

