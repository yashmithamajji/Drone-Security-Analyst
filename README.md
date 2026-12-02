
# Drone Security Analyst

## About the Project
Drone Security Analyst is a Python-based project that analyses drone video footage and detects objects using AI. It stores detection results in a database, identifies repeated observations in simulated security data, and provides an AI assistant to answer questions about the collected information.

## Features
- Extracts frames from drone videos.
- Detects objects using YOLOv8.
- Identifies persons and vehicles.
- Stores detection results in SQLite.
- Searches frames based on detected objects.
- Maintains security event information.
- Generates alerts using simulated security data.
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
│   └── dashboard.py
│
├── database/
│   └── database.py
│
├── tests/
│   ├── test_database.py
│   └── test_object_detector.py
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

Extract video frames:

```bash
python src/video_processor.py
```

Run object detection:

```bash
python src/object_detector.py
```

Create the database and save results:

```bash
python database/database.py
```

Run the main program:

```bash
python src/main.py
```

Run the AI assistant:

```bash
python src/ai_agent.py
```

Start the dashboard:

```bash
python -m streamlit run src/dashboard.py
```

## Database
SQLite is used to store the project information.

Two tables are created:

- detections – stores detected object names, frame names and confidence scores.
- security_events – stores security event descriptions, locations and timestamps.

## Testing
Pytest is used to test the database and object detection results.

Run the tests using:

```bash
python -m pytest -v
```

Current result: 5 tests passed.

## Project Results
- Total video frames analysed: 578
- Total YOLO detections: 417
- Person detections: 7
- Vehicle detections: 410
- Simulated security events: 1

Note: The security event is generated using simulated sample data and is separate from the YOLO video detections.

## Limitations
- Detection accuracy depends on video quality.
- Some frames may not contain detectable objects.
- Security alerts currently use simulated data.
- The project currently uses local video files and a locally running AI model.

## Future Improvements
- Support live drone video.
- Improve object detection accuracy.
- Add real-time telemetry integration.
- Add more security alert conditions.

