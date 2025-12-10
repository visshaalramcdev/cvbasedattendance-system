# train_model.py
import os
import cv2
import numpy as np


def get_images_and_labels(dataset_path="datasets"):
    image_paths = []
    for root, dirs, files in os.walk(dataset_path):
        for file in files:
            if file.endswith(".jpg") or file.endswith(".png"):
                image_paths.append(os.path.join(root, file))

    face_samples = []
    ids = []
    label_map = {}  # maps numeric label -> "id_name"
    for img_path in image_paths:
        pil_img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
        if pil_img is None:
            continue
        filename = os.path.basename(img_path)
        # filename format: <id>_<count>.jpg but parent folder contains id_name
        parent = os.path.basename(os.path.dirname(img_path))
        # parent format: "<id>_<name>"
        try:
            sid, sname = parent.split("_", 1)
        except ValueError:
            sid = parent
            sname = ""
        # convert sid to int label (or use incremental)
        label = int(sid) if sid.isdigit() else hash(parent) & 0x7FFFFFFF
        face_samples.append(pil_img)
        ids.append(label)
        label_map[label] = parent

    return face_samples, ids, label_map


def train(dataset_path="datasets", trainer_path="trainer/trainer.yml"):
    ensure_dir = lambda p: os.makedirs(p, exist_ok=True)
    ensure_dir(os.path.dirname(trainer_path))

    faces, ids, label_map = get_images_and_labels(dataset_path)
    if len(faces) == 0:
        print("[ERROR] No training images found. Run face_register first.")
        return

    recognizer = cv2.face.LBPHFaceRecognizer_create()
    recognizer.train(faces, np.array(ids))
    recognizer.write(trainer_path)
    print(f"[INFO] Training complete. Model saved to {trainer_path}")
    # Save label map for later
    import json
    with open(os.path.join(os.path.dirname(trainer_path), "label_map.json"), "w") as f:
        json.dump({str(k): v for k,v in label_map.items()}, f)
    print("[INFO] Label map saved.")


if __name__ == "__main__":
    train()

