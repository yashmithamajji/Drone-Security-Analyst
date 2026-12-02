
import json
from pathlib import Path
from analyzer import run_analysis, analyze_yolo_detections

# Find the project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Location of the sample drone data
DATA_FILE = BASE_DIR / "demo" / "sample_data.json"


def load_drone_data():
    """Load simulated drone data from JSON."""

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    return data


def process_frames(data):
    """Display information about each drone frame."""

    print("=" * 45)
    print("       DRONE SECURITY ANALYST")
    print("=" * 45)

    print(f"\nDrone ID: {data['drone_id']}")
    print(f"Property: {data['property']}")

    frames = data["frames"]

    for frame in frames:
        frame_id = frame["frame_id"]
        timestamp = frame["timestamp"]
        location = frame["location"]
        altitude = frame["altitude"]
        objects = frame["objects"]
        description = frame["description"]

        time_only = timestamp.split(" ")[1]

        print(f"\nFRAME {frame_id}")
        print("-" * 35)
        print(f"Time: {time_only}")
        print(f"Location: {location}")
        print(f"Altitude: {altitude} m")
        print(f"Description: {description}")
        print(f"Objects: {', '.join(objects)}")

        if objects:
            object_name = objects[0]
            object_name = object_name[0].upper() + object_name[1:]

            print("\nEVENT LOG:")
            print(f"{object_name} spotted at {location}, {time_only[:5]}.")

        print("-" * 35)

    print("\nTotal frames processed:", len(frames))


def main():
    try:
        data = load_drone_data()

        # Process and display drone frames
        process_frames(data)

        # Perform event analysis
        run_analysis(data["frames"])
        analyze_yolo_detections()

    except FileNotFoundError:
        print("Error: Sample drone data file not found.")

    except json.JSONDecodeError:
        print("Error: Invalid JSON data.")

    except KeyError as error:
        print(f"Error: Missing data field {error}")


if __name__ == "__main__":
    main()
