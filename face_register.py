# face_register.py
import cv2
import os
import sys
from datetime import datetime


def ensure_dir(path):
    if not os.path.exists(path):
        os.makedirs(path)


def register_student(student_id, student_name, samples=50):
    dataset_root = "datasets"
    user_folder = os.path.join(dataset_root, f"{student_id}_{student_name}")
    ensure_dir(user_folder)

    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    cam = cv2.VideoCapture(0)
    if not cam.isOpened():
        print("Error: Could not open webcam.")
        return

    print(f"[INFO] Starting capture for {student_name} (ID: {student_id}). Press 'q' to quit early.")
    count = 0
    while True:
        ret, frame = cam.read()
        if not ret:
            print("[ERROR] Failed to read from camera.")
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.2, minNeighbors=5)

        for (x, y, w, h) in faces:
            count += 1
            face_img = gray[y:y+h, x:x+w]
            file_path = os.path.join(user_folder, f"{student_id}_{count}.jpg")
            cv2.imwrite(file_path, face_img)
            cv2.rectangle(frame, (x,y), (x+w, y+h), (0,255,0), 2)
            cv2.putText(frame, f"Samples: {count}/{samples}", (10,30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255,0,0), 2)

        cv2.imshow("Register - Press q to quit", frame)
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q') or count >= samples:
            break

    cam.release()
    cv2.destroyAllWindows()
    print(f"[INFO] Collected {count} face samples for {student_name} at {user_folder}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python face_register.py <student_id> <student_name> [samples]")
        print("Example: python face_register.py 192424067 Regan 50")
    else:
        sid = sys.argv[1]
        sname = sys.argv[2]
        samples = int(sys.argv[3]) if len(sys.argv) >= 4 else 50
        register_student(sid, sname, samples)

