
import sqlite3
from pathlib import Path
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

BASE_DIR = Path(__file__).resolve().parent.parent
DB_FILE = BASE_DIR / "database" / "drone_security.db"

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)


def get_security_data():
    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT object_name, COUNT(*)
        FROM detections
        GROUP BY object_name
    """)
    detection_counts = cursor.fetchall()

    cursor.execute("""
        SELECT event_description, event_type, location, event_time
        FROM security_events
    """)
    events = cursor.fetchall()

    connection.close()

    return detection_counts, events


def ask_security_agent(question):
    detection_counts, events = get_security_data()

    context = f"""
    VERIFIED DETECTION COUNTS:
    {detection_counts}

    RECORDED SECURITY EVENTS:
    {events}
    """

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "You are a Drone Security Analyst AI assistant. "
            "Answer using only the supplied database information. "
            "The detection counts have already been calculated by Python. "
            "Never recalculate or guess these counts. "
            "Do not invent security events."
        ),
        (
            "human",
            "Database information:\n{context}\n\n"
            "User question: {question}"
        )
    ])

    chain = prompt | llm

    response = chain.invoke({
        "context": context,
        "question": question
    })

    print("\n===== DRONE SECURITY AI AGENT =====")
    print(response.content)


if __name__ == "__main__":
    user_question = input("Ask your Drone Security AI Agent: ")
    ask_security_agent(user_question)
