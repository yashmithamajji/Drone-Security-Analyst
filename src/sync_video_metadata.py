
import json
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

METADATA_FILE = BASE_DIR / "frame_metadata.json"
RESULTS_FILE = BASE_DIR / "detection_results.json"
DB_FILE = BASE_DIR / "database" / "drone_security.db"


def sync_video_metadata():
    with open(METADATA_FILE, "r", encoding="utf-8") as file:
        metadata = json.load(file)

    with open(RESULTS_FILE, "r", encoding="utf-8") as file:
        results = json.load(file)

    metadata_map = {
        item["frame"]: item for item in metadata
    }

    # Attach elapsed video timestamps to YOLO results.
    for frame in results:
        frame_name = frame["frame"]

        if frame_name not in metadata_map:
            raise ValueError(
                f"Timestamp metadata missing for {frame_name}"
            )

        frame_info = metadata_map[frame_name]
        frame["elapsed_seconds"] = frame_info["elapsed_seconds"]
        frame["video_timestamp"] = frame_info["timestamp"]

    with open(RESULTS_FILE, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()

    # Add timestamp columns without deleting existing detections.
    columns = {
        row[1] for row in cursor.execute(
            "PRAGMA table_info(detections)"
        ).fetchall()
    }

    if "elapsed_seconds" not in columns:
        cursor.execute(
            "ALTER TABLE detections ADD COLUMN elapsed_seconds REAL"
        )

    if "video_timestamp" not in columns:
        cursor.execute(
            "ALTER TABLE detections ADD COLUMN video_timestamp TEXT"
        )

    # Store metadata for every extracted video frame.
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS video_frames (
            frame_name TEXT PRIMARY KEY,
            frame_number INTEGER,
            elapsed_seconds REAL NOT NULL,
            video_timestamp TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_video_frames_elapsed
        ON video_frames(elapsed_seconds)
    """)

    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_detections_elapsed
        ON detections(elapsed_seconds)
    """)

    cursor.execute("DELETE FROM video_frames")

    cursor.executemany("""
        INSERT INTO video_frames
        (frame_name, frame_number, elapsed_seconds, video_timestamp)
        VALUES (?, ?, ?, ?)
    """, [
        (
            item["frame"],
            item["frame_number"],
            item["elapsed_seconds"],
            item["timestamp"]
        )
        for item in metadata
    ])

    # Attach the matching frame timestamp to every detection.
    for frame in results:
        cursor.execute("""
            UPDATE detections
            SET elapsed_seconds = ?,
                video_timestamp = ?
            WHERE frame_name = ?
        """, (
            frame["elapsed_seconds"],
            frame["video_timestamp"],
            frame["frame"]
        ))

    connection.commit()

    detection_count = cursor.execute(
        "SELECT COUNT(*) FROM detections"
    ).fetchone()[0]

    timestamped_count = cursor.execute("""
        SELECT COUNT(*)
        FROM detections
        WHERE elapsed_seconds IS NOT NULL
    """).fetchone()[0]

    frame_count = cursor.execute(
        "SELECT COUNT(*) FROM video_frames"
    ).fetchone()[0]

    connection.close()

    print("Video timestamp synchronization completed.")
    print("Video frames indexed:", frame_count)
    print("YOLO detections:", detection_count)
    print("Detections with timestamps:", timestamped_count)


if __name__ == "__main__":
    sync_video_metadata()
