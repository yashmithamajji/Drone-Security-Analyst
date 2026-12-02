
from collections import Counter
import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
RESULTS_FILE = BASE_DIR / "detection_results.json"


def run_analysis(frames):
    print("\n")
    print("=" * 45)
    print("       SAMPLE DATA EVENT ANALYSIS")
    print("=" * 45)

    object_counts = Counter()

    for frame in frames:
        for obj in frame["objects"]:
            object_counts[obj] += 1

    print("\nOBJECT DETECTION SUMMARY")

    for obj, count in object_counts.items():
        print(f"{obj}: {count} appearance(s)")

    print("\nREPEATED OBJECT OBSERVATIONS")

    for obj, count in object_counts.items():
        if count > 1:
            print(f"Repeated observation: {obj} appeared {count} times.")

    person_frames = []

    for frame in frames:
        timestamp = frame["timestamp"]
        hour = int(timestamp.split(" ")[1].split(":")[0])

        if (
            "person" in frame["objects"]
            and frame["location"] == "Main Gate"
            and 0 <= hour < 5
        ):
            person_frames.append(frame)

    print("\nSECURITY EVENT ANALYSIS")

    if len(person_frames) >= 2:
        print("ALERT: Repeated person observations at Main Gate.")
        print(
            f"Details: Person observed in {len(person_frames)} "
            "frames during restricted hours."
        )
    else:
        print("No repeated person observations matching the rule.")

    print("\nSAMPLE DATA ANALYSIS COMPLETED")


def analyze_yolo_detections():
    print("\n")
    print("=" * 45)
    print("       YOLO VIDEO DETECTION ANALYSIS")
    print("=" * 45)

    if not RESULTS_FILE.exists():
        print("Error: Detection results file not found.")
        return

    with open(RESULTS_FILE, "r", encoding="utf-8") as file:
        results = json.load(file)

    object_counts = Counter()
    frames_with_detections = 0

    for frame in results:
        detections = frame["detections"]

        if detections:
            frames_with_detections += 1

        for detection in detections:
            object_counts[detection["object"]] += 1

    print("\nYOLO OBJECT SUMMARY")

    if object_counts:
        for obj, count in object_counts.most_common():
            print(f"{obj}: {count} detection(s)")
    else:
        print("No objects detected.")

    print("\nVIDEO ANALYSIS SUMMARY")
    print("Total frames analysed:", len(results))
    print("Frames with detections:", frames_with_detections)
    print("Frames without detections:", len(results) - frames_with_detections)

    print("\nYOLO ANALYSIS COMPLETED")
    print("=" * 45)
