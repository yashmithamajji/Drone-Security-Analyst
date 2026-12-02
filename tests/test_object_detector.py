
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RESULTS_FILE = BASE_DIR / "detection_results.json"


def test_detection_results_file_exists():
    assert RESULTS_FILE.exists()


def test_detection_results_are_valid():
    with open(RESULTS_FILE, "r", encoding="utf-8") as file:
        results = json.load(file)

    assert isinstance(results, list)
    assert len(results) > 0


def test_detection_records_have_required_fields():
    with open(RESULTS_FILE, "r", encoding="utf-8") as file:
        results = json.load(file)

    for frame in results:
        assert "frame" in frame
        assert "detections" in frame

        for detection in frame["detections"]:
            assert "object" in detection
            assert "confidence" in detection
            assert isinstance(detection["confidence"], (int, float))
            assert 0 <= detection["confidence"] <= 1
