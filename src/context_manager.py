
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_FILE = BASE_DIR / "database" / "drone_security.db"


def retrieve_context(search_term):
    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()

    search_term = search_term.strip().lower()

    print("\n" + "=" * 45)
    print("       DRONE CONTEXT MANAGER")
    print("=" * 45)

    # Retrieve matching object detections
    cursor.execute("""
        SELECT frame_name, object_name, confidence
        FROM detections
        WHERE LOWER(object_name) LIKE ?
        ORDER BY frame_name
    """, (f"%{search_term}%",))

    detections = cursor.fetchall()

    print("\nRELATED OBJECT OBSERVATIONS")

    if detections:
        for frame, obj, confidence in detections:
            print(
                f"Object: {obj} | "
                f"Frame: {frame} | "
                f"Confidence: {confidence}"
            )
    else:
        print("No matching object observations found.")

    # Retrieve matching security events
    cursor.execute("""
        SELECT event_type, location, event_time, event_description
        FROM security_events
        WHERE LOWER(event_description) LIKE ?
           OR LOWER(location) LIKE ?
           OR LOWER(event_type) LIKE ?
    """, (
        f"%{search_term}%",
        f"%{search_term}%",
        f"%{search_term}%"
    ))

    events = cursor.fetchall()
    connection.close()

    print("\nRELATED SECURITY EVENTS")

    if events:
        for event_type, location, event_time, description in events:
            print("Event:", event_type)
            print("Location:", location)
            print("Time:", event_time)
            print("Details:", description)
    else:
        print("No matching security events found.")

    print("\nCONTEXT RETRIEVAL COMPLETED")
    print("=" * 45)


if __name__ == "__main__":
    term = input("Enter a search term (person/car/truck/Main Gate): ")
    retrieve_context(term)
