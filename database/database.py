
import sqlite3
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DB_FILE = BASE_DIR / "database" / "drone_security.db"
RESULTS_FILE = BASE_DIR / "detection_results.json"
SAMPLE_DATA_FILE = BASE_DIR / "demo" / "sample_data.json"


def create_database():
    DB_FILE.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS detections (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            frame_name TEXT NOT NULL,
            object_name TEXT NOT NULL,
            confidence REAL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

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

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS drone_telemetry (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            drone_id TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            latitude REAL,
            longitude REAL,
            altitude REAL,
            location TEXT,
            observed_objects TEXT,
            description TEXT
        )
    """)

    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_telemetry_timestamp
        ON drone_telemetry(timestamp)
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

    print(f"Successfully saved {event_count} security event(s) to SQLite.")


def save_drone_telemetry():
    if not SAMPLE_DATA_FILE.exists():
        print("Error: Sample telemetry data file not found.")
        return

    with open(SAMPLE_DATA_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    drone_id = data["drone_id"]
    records = []

    for frame in data["frames"]:
        records.append((
            drone_id,
            frame["timestamp"],
            frame.get("latitude"),
            frame.get("longitude"),
            frame.get("altitude"),
            frame.get("location"),
            json.dumps(frame.get("objects", [])),
            frame.get("description", "")
        ))

    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()

    cursor.execute("DELETE FROM drone_telemetry")

    cursor.executemany("""
        INSERT INTO drone_telemetry
        (
            drone_id,
            timestamp,
            latitude,
            longitude,
            altitude,
            location,
            observed_objects,
            description
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, records)

    connection.commit()
    connection.close()

    print(
        f"Successfully saved {len(records)} simulated "
        "drone telemetry records to SQLite."
    )


if __name__ == "__main__":
    create_database()
    save_yolo_detections()
    save_security_events()
    save_drone_telemetry()
