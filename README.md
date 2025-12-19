📘 Voice-First Multilingual Agentic AI System 🇮🇳
🔖 Project Title

Voice-First Multilingual Agentic AI System for Government Welfare Scheme Assistance

📌 Abstract

This project presents a voice-first, agentic artificial intelligence system designed to assist citizens in identifying government welfare schemes using native Indian languages.
The system demonstrates agentic behavior by autonomously reasoning, planning conversation flow, maintaining memory across turns, invoking tools for decision-making, and handling failures gracefully.

Unlike a traditional chatbot, the system operates as a goal-driven AI agent with explicit states, memory, and validation logic, providing both textual and spoken responses in the user’s preferred language.

🎯 Problem Statement

A large portion of the population in India faces difficulty accessing government welfare schemes due to:

Language barriers

Lack of digital literacy

Complex eligibility rules

English-centric digital systems

There is a need for a simple, voice-first, multilingual AI system that can interact naturally with users and guide them through eligibility checks in their native language.

✅ Objectives

Build a voice-first AI agent

Support multiple Indian languages

Demonstrate agentic behavior (not a simple chatbot)

Implement conversation memory

Use tools for reasoning and decision-making

Handle incorrect inputs using failure handling

Provide a professional, government-style UI

Make the system easy to use for non-technical users

🌐 Supported Languages

The system currently supports the following languages:

Hindi

English

Marathi

Telugu

Tamil

Bengali

Odia

Once the user selects a language, the entire interaction continues in that language, including voice output.

🧠 Agentic Design (Core Concept)
🔹 Why This Is an Agent (Not a Chatbot)

The system qualifies as an agentic AI system because it:

Maintains internal state

Stores and updates memory

Plans next actions based on current state

Uses tools to make decisions

Handles errors and recovery

Operates autonomously after initial input

🔁 Agent Workflow (State Machine)
ASK_LANGUAGE
      ↓
ASK_NAME
      ↓
ASK_AGE
      ↓
ASK_INCOME
      ↓
ASK_CATEGORY
      ↓
ELIGIBILITY_DECISION


Each state:

Validates user input

Updates memory

Decides the next state

🧠 Memory Structure

The agent maintains memory in the following structure:

{
  "language": "odia",
  "lang_code": "or",
  "name": "Sandeep",
  "age": 65,
  "income": 150000,
  "category": "sc",
  "state": "ASK_CATEGORY"
}


This memory persists throughout the conversation until the session is reset.

🛠️ Tool Usage – Eligibility Engine

The agent uses a rule-based eligibility engine as a tool.

Logic Used:

Age ≥ 60 → Old Age Pension

Income < ₹2,00,000 → Housing Scheme

Category SC/ST → Scholarship Scheme

This tool is invoked only after all required data is collected, demonstrating proper agent planning.

❌ Failure Handling & Recovery

The system includes robust failure handling:

Error Case	Handling
User enters numeric name	Rejected, asks again
Invalid language	Prompts valid options
Incomplete data	Agent stays in same state
Wrong input order	Controlled via state machine

This ensures smooth recovery without restarting the conversation.

🔊 Voice-First Interaction

Uses browser-native Web Speech API

Responses are spoken aloud in the selected language

Adjustable speech rate for clarity

No external or paid APIs required

This makes the system accessible to low-literacy users.

🎨 User Interface Design

The UI is designed to resemble a government digital service portal:

Tricolor-inspired header

Ashoka Chakra animation

Clean card-based layout

Smooth CSS animations

Professional typography

Accessible color contrast

The design reflects a real-world engineering project, not a demo chatbot.

🏗️ System Architecture
User (Browser)
   ↓
Frontend (HTML, CSS, JS)
   ↓
Flask Backend
   ↓
Agent State Controller
   ↓
Memory Update
   ↓
Eligibility Engine (Tool)
   ↓
Decision Logic
   ↓
Text + Voice Response

🛠️ Technology Stack
Frontend

HTML5

CSS3 (Animations & UI)

JavaScript

Web Speech API (Text-to-Speech)

Backend

Python

Flask

📂 Project Structure
Browser_Voice_Chatbot/
│
├── app.py          # Agent logic & backend
├── index.html      # Frontend UI
├── README.md       # Documentation

▶️ How to Run the Project
1️⃣ Prerequisites

Python 3.9+

Chrome or Edge browser

2️⃣ Install Dependencies
pip install flask

3️⃣ Run Backend
python app.py

4️⃣ Open Browser
http://127.0.0.1:5000

🧪 Sample Interaction
User: Odia
Agent: ଦୟାକରି ଆପଣଙ୍କ ନାମ କହନ୍ତୁ।
User: Sandeep
User: 65
User: 150000
User: SC
Agent: ଆପଣ ଏହି ଯୋଜନାଗୁଡ଼ିକ ପାଇଁ ଯୋଗ୍ୟ: Old Age Pension, Housing Scheme

🎥 Demo Video Flow

Language selection

Agent asks questions in native language

Memory-driven conversation

Tool-based eligibility check

Failure handling demonstration

Voice output

📊 Evaluation Mapping (Assignment Criteria)
Requirement	Status
Voice-first system	✅
Native Indian language	✅
Agentic reasoning	✅
Tool usage	✅
Memory	✅
Failure handling	✅
Autonomous flow	✅
Professional UI	✅
Runnable code	✅
🎓 Academic Relevance

This project demonstrates concepts from:

Artificial Intelligence

Agent-based systems

Human–Computer Interaction

Conversational AI

e-Governance systems

🧠 Viva-Ready One-Liners

“This is a state-based agentic AI system, not a chatbot.”

“The agent uses memory and tools to make decisions.”

“Failure handling allows recovery without restarting.”

“Voice-first interaction improves accessibility.”

👩‍💻 Author

Sonalipsa
Engineering Capstone / AI-ML Project

GitHub: https://github.com/Sonalipsa1234

📜 License

This project is developed strictly for academic and educational purposes.
