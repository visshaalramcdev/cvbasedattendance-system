# Simple Smart Attendance (Local)

A local face-based attendance system using Python and OpenCV. No cloud services, no email. Attendance is saved to CSV files with Name, ID, Date, and Time.

## Requirements

- Python 3.9+
- OpenCV (cv2)
- numpy
- pandas

## Installation

1. Create a virtual environment (recommended):
   ```bash
   python -m venv venv
   ```

2. Activate the virtual environment:
   - **Windows:**
     ```bash
     venv\Scripts\activate
     ```
   - **Linux/Mac:**
     ```bash
     source venv/bin/activate
     ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Project Structure

```
smart_attendance/
├── datasets/              # Created by face_register.py (subfolders per ID)
├── trainer/               # trainer/trainer.yml and label_map.json
├── attendance/            # CSV logs (attendance/YYYY-MM-DD.csv)
├── face_register.py
├── train_model.py
├── recognize_attendance.py
├── requirements.txt
└── README.md
```

## Usage

### Step 1: Register Users

Capture face samples for each student. Run this command for each student:

```bash
python face_register.py <student_id> <student_name> [samples]
```

**Example:**
```bash
python face_register.py 192424067 Regan 50
python face_register.py 192424070 Pruthevi 50
```

- This creates a folder `datasets/<id>_<name>/` with face images
- Default is 50 samples (you can specify a different number)
- Press 'q' to quit early
- Make sure your face is well-lit and clearly visible in the camera

### Step 2: Train the Model

After registering all users, train the LBPH face recognizer:

```bash
python train_model.py
```

This will:
- Read all images from the `datasets/` folder
- Train the LBPH recognizer
- Save the model to `trainer/trainer.yml`
- Save a label map to `trainer/label_map.json`

### Step 3: Run Recognition & Mark Attendance

Start the live webcam recognition:

```bash
python recognize_attendance.py
```

**Features:**
- Detects faces in real-time using your webcam
- Recognizes registered students
- Automatically marks attendance once per day
- Shows bounding boxes and names on screen
- Green box = recognized person
- Red box = unknown person
- Press 'q' to quit

**Attendance Files:**
- Saved to `attendance/YYYY-MM-DD.csv`
- Columns: ID, Name, Date, Time
- Each person is marked only once per day (no duplicates)

## Configuration

### Confidence Threshold

In `recognize_attendance.py`, you can adjust the confidence threshold:

```python
main(confidence_threshold=70)
```

- **Lower value (e.g., 60)** = Stricter recognition (fewer false positives, but might miss some)
- **Higher value (e.g., 80)** = More lenient (might have false positives)
- Recommended range: 60-75

## Troubleshooting

1. **Webcam not opening:**
   - Make sure no other application is using the webcam
   - Check if your webcam is properly connected

2. **No faces detected:**
   - Ensure good lighting
   - Face the camera directly
   - Check if the face cascade file exists

3. **Poor recognition:**
   - Capture more samples during registration (increase from 50 to 100)
   - Ensure consistent lighting between registration and recognition
   - Adjust the confidence threshold

4. **Module not found errors:**
   - Make sure you've activated the virtual environment
   - Run `pip install -r requirements.txt` again

## Notes

- The system works entirely offline (no internet required)
- All data is stored locally
- Attendance is saved daily in separate CSV files
- Each person can only be marked once per day

