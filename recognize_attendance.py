# recognize_attendance.py
import cv2
import os
import json
import pandas as pd
from datetime import datetime
import numpy as np


TRAINER_PATH = "trainer/trainer.yml"
LABELMAP_PATH = "trainer/label_map.json"
CASCADE_PATH = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
ATT_DIR = "attendance"


def ensure_dir(p):
    if not os.path.exists(p):
        os.makedirs(p)


def load_label_map(path=LABELMAP_PATH):
    if not os.path.exists(path):
        return {}
    with open(path, "r") as f:
        data = json.load(f)
    # keys are label strings -> value parent folder name
    return {int(k): v for k,v in data.items()}


def mark_attendance(label, label_str):
    ensure_dir(ATT_DIR)
    date_str = datetime.now().strftime("%Y-%m-%d")
    csv_path = os.path.join(ATT_DIR, f"{date_str}.csv")
    if os.path.exists(csv_path):
        df = pd.read_csv(csv_path)
    else:
        df = pd.DataFrame(columns=["ID", "Name", "Date", "Time"])

    # parse label_str which is "<id>_<name>"
    try:
        sid, sname = label_str.split("_", 1)
    except ValueError:
        sid = str(label)
        sname = label_str

    # If already present today, do not duplicate
    if not ((df["ID"] == sid) & (df["Date"] == date_str)).any():
        t = datetime.now().strftime("%H:%M:%S")
        new = pd.DataFrame({"ID": [sid], "Name": [sname], "Date": [date_str], "Time": [t]})
        df = pd.concat([df, new], ignore_index=True)
        df.to_csv(csv_path, index=False)
        print(f"[ATTENDANCE] Marked {sname} ({sid}) at {t}")
    else:
        # already marked
        pass


def main(confidence_threshold=70):
    if not os.path.exists(TRAINER_PATH):
        print(f"[ERROR] Trainer file not found at {TRAINER_PATH}. Run train_model.py first.")
        return

    label_map = load_label_map()
    recognizer = cv2.face.LBPHFaceRecognizer_create()
    recognizer.read(TRAINER_PATH)
    face_cascade = cv2.CascadeClassifier(CASCADE_PATH)

    cam = cv2.VideoCapture(0)
    if not cam.isOpened():
        print("[ERROR] Could not open webcam.")
        return

    print("[INFO] Starting recognition. Press 'q' to quit.")
    while True:
        ret, frame = cam.read()
        if not ret:
            break
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.2, minNeighbors=5)

        for (x,y,w,h) in faces:
            roi_gray = gray[y:y+h, x:x+w]
            label, confidence = recognizer.predict(roi_gray)
            if confidence < confidence_threshold:
                label_str = label_map.get(label, f"{label}_Unknown")
                # show name
                try:
                    sid, sname = label_str.split("_", 1)
                except ValueError:
                    sid = str(label)
                    sname = label_str
                text = f"{sname} ({round(confidence,1)})"
                cv2.putText(frame, text, (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,255,0), 2)
                cv2.rectangle(frame, (x,y), (x+w, y+h), (0,255,0), 2)
                # mark attendance
                mark_attendance(label, label_str)
            else:
                cv2.putText(frame, "Unknown", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,0,255), 2)
                cv2.rectangle(frame, (x,y), (x+w, y+h), (0,0,255), 2)

        cv2.imshow("Attendance - press q to quit", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cam.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()

