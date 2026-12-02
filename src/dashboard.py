
import sqlite3
import sys
from pathlib import Path

import pandas as pd
import streamlit as st
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

DB_FILE = BASE_DIR / "database" / "drone_security.db"

st.set_page_config(
    page_title="Drone Security Analyst",
    page_icon="🚁",
    layout="wide"
)

st.title("🚁 Drone Security Analyst")
st.caption("AI-Powered Drone Surveillance and Security Monitoring")


# Initialize database automatically if it does not exist
def initialize_database():
    from database.database import (
        create_database,
        save_yolo_detections,
        save_security_events
    )

    DB_FILE.parent.mkdir(parents=True, exist_ok=True)

    create_database()
    save_yolo_detections()
    save_security_events()


# Connect to database
def get_database_data():
    connection = sqlite3.connect(DB_FILE)

    detections = pd.read_sql_query("""
        SELECT frame_name, object_name, confidence
        FROM detections
    """, connection)

    events = pd.read_sql_query("""
        SELECT event_description, event_type, location, event_time
        FROM security_events
    """, connection)

    connection.close()

    return detections, events


# Load data
if not DB_FILE.exists():
    try:
        with st.spinner("Initializing security database..."):
            initialize_database()
    except Exception as error:
        st.error(f"Database initialization failed: {error}")
        st.stop()

detections, events = get_database_data()


# Dashboard metrics
st.subheader("Security Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Detections", len(detections))

col2.metric(
    "Persons Detected",
    len(detections[detections["object_name"] == "person"])
)

col3.metric(
    "Vehicles Detected",
    len(detections[
        detections["object_name"].isin(["car", "truck", "bus"])
    ])
)

col4.metric("Security Events", len(events))

st.divider()


# Object detection chart
st.subheader("Object Detection Analysis")

if not detections.empty:
    object_counts = detections["object_name"].value_counts()
    st.bar_chart(object_counts)
else:
    st.info("No detections available.")

st.divider()


# Detection records
st.subheader("Detection Records")

if not detections.empty:
    st.dataframe(detections, width="stretch")

st.divider()


# Security events
st.subheader("Security Alerts")

if events.empty:
    st.success("No security events recorded.")
else:
    for _, event in events.iterrows():
        st.warning(
            f"**{event['event_type']}**\n\n"
            f"Location: {event['location']}\n\n"
            f"Details: {event['event_description']}\n\n"
            f"Time: {event['event_time']}"
        )

st.divider()


# AI Assistant
st.subheader("🤖 AI Security Assistant")

question = st.text_input(
    "Ask a question about your drone security data:"
)

if st.button("Ask AI"):
    if question.strip():
        try:
            llm = ChatOllama(
                model="llama3.2:3b",
                temperature=0
            )

            context = f"""
            Detection counts:
            {detections["object_name"].value_counts().to_dict()}

            Security events:
            {events.to_dict(orient="records")}
            """

            prompt = ChatPromptTemplate.from_messages([
                (
                    "system",
                    "You are a Drone Security Analyst. "
                    "Answer using only the supplied database information. "
                    "Do not invent detections or events."
                ),
                (
                    "human",
                    "Database information:\n{context}\n\n"
                    "Question: {question}"
                )
            ])

            chain = prompt | llm

            with st.spinner("AI is analysing your question..."):
                response = chain.invoke({
                    "context": context,
                    "question": question
                })

            st.success("AI Response")
            st.write(response.content)

        except Exception as error:
            if "Connection refused" in str(error):
                st.info(
                    "AI Assistant is available when running the application "
                    "locally with Ollama."
                )
            else:
                st.error(f"AI Assistant Error: {error}")
    else:
        st.warning("Please enter a question.")

st.divider()

st.caption(
    "Drone Security Analyst | Powered by Python, YOLO, SQLite, "
    "LangChain and Ollama"
)
