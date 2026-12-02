
import sqlite3
from pathlib import Path
import cv2

BASE_DIR = Path(__file__).resolve().parent.parent
DB_FILE = BASE_DIR / "database" / "drone_security.db"
DETECTED_FRAMES_DIR = BASE_DIR / "detected_frames"


def search_frames(object_name):
    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT frame_name, object_name, confidence
        FROM detections
        WHERE LOWER(object_name) = LOWER(?)
        ORDER BY frame_name
    """, (object_name,))

    results = cursor.fetchall()
    connection.close()

    print("\n" + "=" * 45)
    print("       FRAME SEARCH RESULTS")
    print("=" * 45)

    if not results:
        print(f"No detections found for: {object_name}")
        return

    print(f"\nSearch object: {object_name}")
    print(f"Total detections found: {len(results)}")

    for frame, obj, confidence in results:
        print(f"\nFrame: {frame}")
        print(f"Object: {obj}")
        print(f"Confidence: {confidence}")

        image_path = DETECTED_FRAMES_DIR / frame

        if image_path.exists():
            image = cv2.imread(str(image_path))

            if image is not None:
                cv2.imshow(f"Detection: {frame}", image)
                cv2.waitKey(0)
                cv2.destroyAllWindows()
            else:
                print("Could not read the image.")
        else:
            print("Image file not found:", image_path)

    print("\nFRAME SEARCH COMPLETED")
    print("=" * 45)


if __name__ == "__main__":
    search_term = input(
        "Enter an object to search (person/car/truck/bus): "
    )
    search_frames(search_term.strip())
