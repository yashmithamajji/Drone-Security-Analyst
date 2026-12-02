
# Drone Security Analyst
## System Architecture

### 1. Overview

The Drone Security Analyst uses a modular architecture to process simulated drone video frames and telemetry data, analyse security events, store observations and generate alerts.

### 2. Input Layer

The system receives two inputs:

**Video Input**
- Sample video footage or simulated video frames.
- Individual frames with timestamps.
- Frame descriptions and visual observations.

**Telemetry Input**
- Timestamp.
- Drone latitude and longitude.
- Altitude.
- Monitoring location.

### 3. Processing Layer

**Video Analyzer**
- Processes video frames.
- Uses a Vision-Language Model (VLM).
- Generates descriptions of frame contents.
- Identifies relevant objects and activities.

**Telemetry Processor**
- Processes drone position, altitude and timestamps.
- Associates telemetry information with video observations.

**Event Detection**
- Combines video observations and telemetry.
- Identifies meaningful security events.

### 4. Context Management Layer

- Maintains information across multiple frames.
- Connects repeated object appearances.
- Tracks events using timestamps and locations.
- Provides historical context to the AI agent.

### 5. Storage Layer

SQLite Database stores:

- Video frame information.
- Frame descriptions.
- Detected objects.
- Drone telemetry.
- Security events.
- Generated alerts.

Frame indexing enables searches by object, timestamp and location.

### 6. Intelligence Layer

**Alert Engine**
- Checks predefined security rules.
- Generates alerts when configured conditions are met.

**LangChain AI Agent**
- Retrieves stored event information.
- Answers questions about recorded activities.
- Generates context-aware recommendations.
- Provides video summaries.

### 7. Output Layer

**Streamlit Dashboard**
- Displays analysed video frames.
- Shows detected objects.
- Displays event logs and alerts.
- Provides an interface for querying the AI agent.

### 8. System Data Flow

1. Receive simulated video frames and telemetry.
2. Process frames using the video analyzer.
3. Extract object descriptions and observations.
4. Combine observations with telemetry.
5. Store frames and events in SQLite.
6. Index frames for searching.
7. Check security rules and generate alerts.
8. Provide stored context to the LangChain agent.
9. Display results through the dashboard.

### 9. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Video Processing | OpenCV |
| Vision-Language Model | Hugging Face |
| AI Agent | LangChain |
| Database | SQLite |
| User Interface | Streamlit |
| Testing | Pytest |

### 10. Design Considerations

- Modular application structure.
- Searchable frame-level records.
- Context-aware event analysis.
- Configurable alert rules.
- Clear separation between processing, storage and presentation.
