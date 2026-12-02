
import cv2
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
METADATA_FILE = BASE_DIR / "frame_metadata.json"


def extract_frames(video_path, output_folder="extracted_frames"):
    """Extract video frames and record their elapsed timestamps."""

    video_path = Path(video_path)
    if not video_path.is_absolute():
        video_path = BASE_DIR / video_path

    output_folder = Path(output_folder)
    if not output_folder.is_absolute():
        output_folder = BASE_DIR / output_folder

    if not video_path.exists():
        print("Error: Video file not found.")
        return

    output_folder.mkdir(parents=True, exist_ok=True)

    video = cv2.VideoCapture(str(video_path))

    if not video.isOpened():
        print("Error: Could not open video.")
        return

    fps = video.get(cv2.CAP_PROP_FPS)

    if fps <= 0:
        video.release()
        print("Error: Invalid video frame rate.")
        return

    frame_count = 0
    metadata = []

    while True:
        success, frame = video.read()

        if not success:
            break

        elapsed_seconds = frame_count / fps
        frame_count += 1

        frame_filename = f"frame_{frame_count}.jpg"
        frame_path = output_folder / frame_filename

        if not cv2.imwrite(str(frame_path), frame):
            print(f"Warning: Could not save {frame_filename}")
            continue

        metadata.append({
            "frame": frame_filename,
            "frame_number": frame_count,
            "elapsed_seconds": round(elapsed_seconds, 3),
            "timestamp": f"{elapsed_seconds:.3f} seconds from video start"
        })

    video.release()

    with open(METADATA_FILE, "w", encoding="utf-8") as file:
        json.dump(metadata, file, indent=4)

    print(f"Total frames extracted: {len(metadata)}")
    print(f"Video FPS: {fps:.3f}")
    print(f"Frame timestamps saved to: {METADATA_FILE}")
    print(f"Frames saved in: {output_folder}")


if __name__ == "__main__":
    video_path = BASE_DIR / "demo" / "sample_video.mp4"
    extract_frames(video_path)
