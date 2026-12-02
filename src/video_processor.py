
import cv2
from pathlib import Path


def extract_frames(video_path, output_folder="extracted_frames"):
    """Extract frames from a video using OpenCV."""

    video_path = Path(video_path)
    output_folder = Path(output_folder)

    if not video_path.exists():
        print("Error: Video file not found.")
        return

    output_folder.mkdir(parents=True, exist_ok=True)

    video = cv2.VideoCapture(str(video_path))

    if not video.isOpened():
        print("Error: Could not open video.")
        return

    frame_count = 0

    while True:
        success, frame = video.read()

        if not success:
            break

        frame_count += 1

        frame_filename = output_folder / f"frame_{frame_count}.jpg"
        cv2.imwrite(str(frame_filename), frame)

    video.release()

    print(f"Total frames extracted: {frame_count}")
    print(f"Frames saved in: {output_folder}")


if __name__ == "__main__":
    BASE_DIR = Path(__file__).resolve().parent.parent
    video_path = BASE_DIR / "demo" / "sample_video.mp4"

    extract_frames(video_path)
