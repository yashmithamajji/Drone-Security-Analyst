
# Drone Security Analyst
### AI-Powered Drone Surveillance and Security Monitoring

## About the Project

Drone Security Analyst is a Python-based project that analyses drone video footage and detects objects using YOLOv8. It stores detection results, simulated drone telemetry, and security events in SQLite. It also supports timestamp-based video frame indexing, object-based frame search, and an AI assistant for querying collected information.

## Features

- Extracts frames from drone videos using OpenCV.
- Detects persons and vehicles using YOLOv8.
- Stores detection results in SQLite.
- Stores simulated drone telemetry, including location, altitude, and timestamps.
- Indexes extracted video frames with elapsed timestamps.
- Associates YOLO detections with their corresponding video frame timestamps.
- Searches frames based on detected objects.
- Maintains security event information.
- Generates alerts using predefined rules and simulated security data.
- Provides an AI assistant using LangChain and Ollama.
- Displays results through a Streamlit dashboard.
- Includes automated testing using Pytest.

## Technologies Used

- Python
- OpenCV
- YOLOv8
- SQLite
- LangChain
- Ollama
- Streamlit
- Pandas
- Pytest

## Project Structure

```text
Drone-Security-Analyst/
│
├── src/
│   ├── main.py
│   ├── analyzer.py
│   ├── video_processor.py
│   ├── object_detector.py
│   ├── frame_search.py
│   ├── context_manager.py
│   ├── ai_agent.py
│   ├── dashboard.py
│   └── sync_video_metadata.py
│
├── database/
│   └── database.py
│
├── tests/
│   ├── test_database.py
│   ├── test_object_detector.py
│   └── test_metadata.py
│
├── docs/
│   ├── feature_spec.md
│   ├── architecture.md
│   └── system_flowchart.md
│
├── demo/
│   ├── sample_data.json
│   └── sample_video.mp4
│
├── extracted_frames/
├── detected_frames/
├── detection_results.json
├── frame_metadata.json
├── requirements.txt
└── README.md
```

## Installation

1. Create a virtual environment:

```bash
python3 -m venv venv
```

2. Activate the environment:

```bash
source venv/bin/activate
```

3. Install the required packages:

```bash
pip install -r requirements.txt
```

4. Install Ollama and download the model:

```bash
ollama pull llama3.2:3b
```

## How to Run

### 1. Extract Video Frames

```bash
python src/video_processor.py
```

This extracts video frames and generates `frame_metadata.json`, containing frame numbers and elapsed timestamps.

### 2. Run Object Detection

```bash
python src/object_detector.py
```

This performs YOLOv8 object detection and generates `detection_results.json`.

### 3. Initialize the Database

```bash
python database/database.py
```

This creates the SQLite tables and stores detection results, simulated telemetry, and security events.

### 4. Synchronize Video Frame Timestamps

```bash
python src/sync_video_metadata.py
```

This indexes extracted video frames and associates elapsed video timestamps with YOLO detections in SQLite.

### 5. Run the Main Program

```bash
python src/main.py
```

### 6. Run the AI Assistant

Start Ollama locally, then run:

```bash
python src/ai_agent.py
```

### 7. Start the Dashboard

```bash
python -m streamlit run src/dashboard.py
```

## Database

SQLite is used to store project information.

The database contains the following tables:

- **detections** – Stores detected object names, frame names, confidence scores, and video elapsed timestamps.
- **security_events** – Stores security event descriptions, locations, event types, and timestamps.
- **drone_telemetry** – Stores simulated drone telemetry, including drone ID, timestamps, GPS coordinates, altitude, location, and observed objects.
- **video_frames** – Stores extracted frame names, frame numbers, and elapsed video timestamps.

## Video Timestamp Indexing

The project extracts 578 frames from the sample video and assigns each frame an elapsed timestamp relative to the beginning of the video.

YOLO detections are associated with their corresponding frame timestamps and stored in SQLite.

**Note:** Simulated telemetry uses absolute date-time values, whereas video timestamps are relative to the beginning of the video. They are indexed separately; absolute synchronization between telemetry and video has not been established.

## Testing

Pytest is used to test database operations, object detection results, telemetry storage, and video timestamp indexing.

Run the tests using:

```bash
python -m pytest -v
```

**Latest test result: 9 tests passed.**

## Project Results

- Total video frames analysed: 578
- Total YOLO detections: 417
- Person detections: 7
- Vehicle detections: 410
- Simulated security events: 1
- Simulated telemetry records: 5
- Video frames indexed with timestamps: 578
- YOLO detections associated with timestamps: 417

**Note:** The security event and telemetry records are generated using simulated sample data and are separate from the actual YOLO video detections.

## Limitations

- Detection accuracy depends on video quality.
- Some frames may not contain detectable objects.
- Security alerts currently use simulated data.
- The project currently uses local video files rather than a live drone feed.
- Telemetry and video timestamps are indexed separately and are not synchronized to a common clock.
- The AI assistant requires a locally running Ollama service. It is not available in the deployed Streamlit Cloud environment.

## Future Improvements

- Support live drone video.
- Improve object detection accuracy.
- Integrate real-time drone telemetry.
- Add more security alert conditions.
- Implement synchronized telemetry and video event correlation.
