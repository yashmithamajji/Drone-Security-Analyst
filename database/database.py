
import sqlite3
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DB_FILE = BASE_DIR / "database" / "drone_security.db"
RESULTS_FILE = BASE_DIR / "detection_results.json"
SAMPLE_DATA_FILE = BASE_DIR / "demo" / "sample_data.json"


def create_database():
    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()

    # Table for YOLO object detections
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS detections (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            frame_name TEXT NOT NULL,
            object_name TEXT NOT NULL,
            confidence REAL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Table for security events
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS security_events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            event_description TEXT NOT NULL,
            event_type TEXT,
            location TEXT,
            event_time TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()

    print("Database and tables created successfully!")


def save_yolo_detections():
    if not RESULTS_FILE.exists():
        print("Error: Detection results file not found.")
        return

    with open(RESULTS_FILE, "r", encoding="utf-8") as file:
        results = json.load(file)

    records = []

    for frame in results:
        frame_name = frame["frame"]

        for detection in frame["detections"]:
            records.append((
                frame_name,
                detection["object"],
                detection["confidence"]
            ))

    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()

    # Remove old records to prevent duplicates
    cursor.execute("DELETE FROM detections")

    cursor.executemany("""
        INSERT INTO detections
        (frame_name, object_name, confidence)
        VALUES (?, ?, ?)
    """, records)

    connection.commit()
    connection.close()

    print(f"Successfully saved {len(records)} YOLO detections to SQLite.")


def save_security_events():
    if not SAMPLE_DATA_FILE.exists():
        print("Error: Sample data file not found.")
        return

    with open(SAMPLE_DATA_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    person_frames = []

    for frame in data["frames"]:
        hour = int(frame["timestamp"].split(" ")[1].split(":")[0])

        if (
            "person" in frame["objects"]
            and frame["location"] == "Main Gate"
            and 0 <= hour < 5
        ):
            person_frames.append(frame)

    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()

    # Remove previous generated security events
    cursor.execute("DELETE FROM security_events")

    if len(person_frames) >= 2:
        timestamps = [
            frame["timestamp"] for frame in person_frames
        ]

        description = (
            f"Person observed {len(person_frames)} times "
            "at Main Gate during restricted hours."
        )

        cursor.execute("""
            INSERT INTO security_events
            (event_description, event_type, location, event_time)
            VALUES (?, ?, ?, ?)
        """, (
            description,
            "Repeated Person Observation",
            "Main Gate",
            ", ".join(timestamps)
        ))

    connection.commit()
    connection.close()

    event_count = 1 if len(person_frames) >= 2 else 0

    print(
        f"Successfully saved {event_count} security event(s) to SQLite."
    )


if __name__ == "__main__":
    create_database()
    save_yolo_detections()
    save_security_events()
