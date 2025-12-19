# Voice-First Multilingual Agentic AI System 🇮🇳

## 📌 Project Overview
This project is a **voice-first, agentic AI system** designed to assist citizens in identifying **government welfare schemes** using **native Indian languages**.  
The system goes beyond a traditional chatbot by incorporating **autonomous reasoning, planning, memory, tool usage, and failure handling**.

The user interacts with the agent in their preferred language, and the agent responds both **textually and through voice output**, making the system accessible to a wider audience.

---

## 🎯 Objectives
- Build a **voice-first AI agent**
- Support **multiple Indian languages**
- Demonstrate **agentic behavior** (state-based reasoning)
- Implement **memory across conversation turns**
- Use tools for **decision making**
- Handle incorrect user inputs gracefully
- Provide a **professional, government-style UI**

---

## 🌐 Supported Languages
- Hindi  
- English  
- Marathi  
- Telugu  
- Tamil  
- Bengali  
- Odia  

Once a language is selected, the agent continues the entire conversation in that language.

---

## 🧠 Agentic Features
- **State Machine Workflow**  
  ASK_LANGUAGE → ASK_NAME → ASK_AGE → ASK_INCOME → ASK_CATEGORY → RESULT

- **Memory Management**  
  Stores language, name, age, income, category, and conversation state.

- **Tool Usage**  
  An eligibility engine evaluates government schemes based on user inputs.

- **Failure Handling**  
  Invalid inputs (e.g., numeric name) are detected and corrected without restarting the session.

---

## 🛠️ Technology Stack
### Frontend
- HTML5  
- CSS3 (Animated Government-style UI)
- JavaScript  
- Web Speech API (Text-to-Speech)

### Backend
- Python  
- Flask  

---

## 🏗️ System Architecture
