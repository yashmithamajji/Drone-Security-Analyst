
# System Flowchart

```mermaid
flowchart TD
    A["Simulated Drone Video"] --> C["Video Frame Processing"]
    B["Simulated Telemetry"] --> D["Telemetry Processing"]

    C --> E["VLM Analysis"]
    E --> F["Object and Activity Detection"]

    F --> G["Event Detection"]
    D --> G

    G --> H["Context Management"]
    H --> I[("SQLite Database")]

    I --> J["Frame Indexing and Search"]
    I --> K["Security Alert Engine"]
    I --> L["LangChain AI Agent"]

    J --> M["Streamlit Dashboard"]
    K --> M
    L --> M

    M --> N["Events, Alerts and AI Responses"]
```
