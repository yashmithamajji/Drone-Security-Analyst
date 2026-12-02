
from ultralytics import YOLO
from pathlib import Path
from collections import Counter
import cv2
import json

BASE_DIR = Path(__file__).resolve().parent.parent

FRAMES_DIR = BASE_DIR / "extracted_frames"
OUTPUT_DIR = BASE_DIR / "detected_frames"
RESULTS_FILE = BASE_DIR / "detection_results.json"

CONFIDENCE_THRESHOLD = 0.50

# COCO class IDs
ALLOWED_CLASSES = {
    0: "person",
    2: "car",
    3: "motorcycle",
    5: "bus",
    7: "truck"
}


def detect_objects():

    print("=" * 45)
    print("       DRONE OBJECT DETECTION")
    print("=" * 45)

    if not FRAMES_DIR.exists():
        print("Error: Extracted frames folder not found.")
        return

    frame_files = sorted(FRAMES_DIR.glob("*.jpg"))

    if not frame_files:
        print("Error: No image frames found.")
        return

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    model = YOLO("yolov8n.pt")

    object_counts = Counter()
    all_results = []

    for frame_path in frame_files:

        results = model(
            str(frame_path),
            conf=CONFIDENCE_THRESHOLD,
            classes=list(ALLOWED_CLASSES.keys()),
            verbose=False
        )

        result = results[0]

        annotated_frame = result.plot(
            boxes=True,
            labels=True,
            conf=True
        )

        output_path = OUTPUT_DIR / frame_path.name
        cv2.imwrite(str(output_path), annotated_frame)

        detected_objects = []

        if result.boxes is not None:

            for box in result.boxes:

                class_id = int(box.cls[0])
                confidence = float(box.conf[0])

                object_name = ALLOWED_CLASSES[class_id]

                object_counts[object_name] += 1

                detected_objects.append({
                    "object": object_name,
                    "confidence": round(confidence, 3)
                })

        all_results.append({
            "frame": frame_path.name,
            "detections": detected_objects
        })

    with open(RESULTS_FILE, "w", encoding="utf-8") as file:
        json.dump(all_results, file, indent=4)

    print("\nOBJECT DETECTION SUMMARY")

    for obj, count in object_counts.most_common():
        print(f"{obj}: {count} detection(s)")

    print("\nTotal frames analysed:", len(frame_files))
    print("Annotated images saved in:", OUTPUT_DIR)
    print("Detection data saved in:", RESULTS_FILE)

    print("\nOBJECT DETECTION COMPLETED")
    print("=" * 45)


if __name__ == "__main__":
    detect_objects()
