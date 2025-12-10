# check_setup.py - Quick setup verification script
import sys
import os

def check_python_version():
    """Check if Python version is 3.9+"""
    version = sys.version_info
    if version.major >= 3 and version.minor >= 9:
        print(f"[OK] Python version: {version.major}.{version.minor}.{version.micro}")
        return True
    else:
        print(f"[FAIL] Python version: {version.major}.{version.minor}.{version.micro} (Need 3.9+)")
        return False

def check_dependencies():
    """Check if all required packages are installed"""
    packages = {
        'cv2': 'opencv-python',
        'numpy': 'numpy',
        'pandas': 'pandas'
    }
    
    all_ok = True
    for module, package in packages.items():
        try:
            __import__(module)
            print(f"[OK] {package} installed")
        except ImportError:
            print(f"[FAIL] {package} NOT installed - Run: pip install {package}")
            all_ok = False
    
    # Check for opencv-contrib (needed for LBPH)
    try:
        import cv2
        if hasattr(cv2.face, 'LBPHFaceRecognizer_create'):
            print("[OK] opencv-contrib-python installed (LBPH available)")
        else:
            print("[FAIL] opencv-contrib-python NOT installed - Run: pip install opencv-contrib-python")
            all_ok = False
    except:
        print("[FAIL] Cannot check opencv-contrib")
        all_ok = False
    
    return all_ok

def check_webcam():
    """Check if webcam is accessible"""
    try:
        import cv2
        cap = cv2.VideoCapture(0)
        if cap.isOpened():
            ret, frame = cap.read()
            cap.release()
            if ret:
                print("[OK] Webcam accessible and working")
                return True
            else:
                print("[WARN] Webcam opened but cannot read frames")
                return False
        else:
            print("[FAIL] Webcam cannot be opened (may be in use by another app)")
            return False
    except Exception as e:
        print(f"[FAIL] Webcam check failed: {e}")
        return False

def check_face_cascade():
    """Check if face cascade file exists"""
    try:
        import cv2
        cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
        if os.path.exists(cascade_path):
            print(f"[OK] Face cascade file found")
            return True
        else:
            print(f"[FAIL] Face cascade file not found at: {cascade_path}")
            return False
    except Exception as e:
        print(f"[FAIL] Cannot check face cascade: {e}")
        return False

def check_project_structure():
    """Check if project files exist"""
    files = [
        'face_register.py',
        'train_model.py',
        'recognize_attendance.py',
        'requirements.txt',
        'README.md'
    ]
    
    all_ok = True
    for file in files:
        if os.path.exists(file):
            print(f"[OK] {file} exists")
        else:
            print(f"[FAIL] {file} NOT found")
            all_ok = False
    
    return all_ok

def check_trained_model():
    """Check if model has been trained"""
    if os.path.exists('trainer/trainer.yml'):
        print("[OK] Trained model exists (trainer/trainer.yml)")
        if os.path.exists('trainer/label_map.json'):
            print("[OK] Label map exists (trainer/label_map.json)")
            return True
        else:
            print("[WARN] Model exists but label_map.json missing")
            return False
    else:
        print("[INFO] No trained model yet (run train_model.py after registration)")
        return False

def check_datasets():
    """Check if any datasets exist"""
    if os.path.exists('datasets'):
        count = 0
        for root, dirs, files in os.walk('datasets'):
            count += len([f for f in files if f.endswith(('.jpg', '.png'))])
        
        if count > 0:
            print(f"[OK] Found {count} face images in datasets/")
            return True
        else:
            print("[INFO] datasets/ folder exists but no images found")
            return False
    else:
        print("[INFO] No datasets folder yet (run face_register.py first)")
        return False

def main():
    print("=" * 50)
    print("Smart Attendance System - Setup Check")
    print("=" * 50)
    print()
    
    results = []
    
    print("1. Python Version:")
    results.append(check_python_version())
    print()
    
    print("2. Dependencies:")
    results.append(check_dependencies())
    print()
    
    print("3. Webcam:")
    results.append(check_webcam())
    print()
    
    print("4. Face Cascade:")
    results.append(check_face_cascade())
    print()
    
    print("5. Project Files:")
    results.append(check_project_structure())
    print()
    
    print("6. Datasets:")
    check_datasets()  # Info only, not critical
    print()
    
    print("7. Trained Model:")
    check_trained_model()  # Info only, not critical
    print()
    
    print("=" * 50)
    critical_checks = results[:5]  # First 5 are critical
    if all(critical_checks):
        print("[SUCCESS] All critical checks passed! System is ready to use.")
        print()
        print("Next steps:")
        print("  1. Register a student: python face_register.py 001 TestUser 30")
        print("  2. Train model: python train_model.py")
        print("  3. Run recognition: python recognize_attendance.py")
    else:
        print("[FAIL] Some critical checks failed. Please fix the issues above.")
    print("=" * 50)

if __name__ == "__main__":
    main()

