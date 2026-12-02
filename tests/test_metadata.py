
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_FILE = BASE_DIR / "database" / "drone_security.db"


def get_connection():
    return sqlite3.connect(DB_FILE)


def test_telemetry_table_contains_records():
    connection = get_connection()
    count = connection.execute(
        "SELECT COUNT(*) FROM drone_telemetry"
    ).fetchone()[0]
    connection.close()

    assert count > 0


def test_video_frames_are_indexed():
    connection = get_connection()
    count = connection.execute(
        "SELECT COUNT(*) FROM video_frames"
    ).fetchone()[0]
    connection.close()

    assert count > 0


def test_all_detections_have_timestamps():
    connection = get_connection()

    total = connection.execute(
        "SELECT COUNT(*) FROM detections"
    ).fetchone()[0]

    timestamped = connection.execute(
        "SELECT COUNT(*) FROM detections "
        "WHERE elapsed_seconds IS NOT NULL "
        "AND video_timestamp IS NOT NULL"
    ).fetchone()[0]

    connection.close()

    assert total > 0
    assert timestamped == total


def test_video_timestamps_are_valid():
    connection = get_connection()

    result = connection.execute("""
        SELECT MIN(elapsed_seconds), MAX(elapsed_seconds)
        FROM video_frames
    """).fetchone()

    connection.close()

    assert result[0] == 0.0
    assert result[1] > result[0]
