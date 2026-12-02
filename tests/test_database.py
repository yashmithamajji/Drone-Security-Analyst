
import sqlite3

def test_database_connection():
    connection = sqlite3.connect(":memory:")
    assert connection is not None
    connection.close()


def test_detections_table_exists():
    connection = sqlite3.connect(":memory:")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE detections (
            id INTEGER PRIMARY KEY,
            frame_name TEXT,
            object_name TEXT,
            confidence REAL
        )
    """)

    cursor.execute("""
        SELECT name FROM sqlite_master
        WHERE type='table' AND name='detections'
    """)

    assert cursor.fetchone() is not None
    connection.close()
