# Sentinel Architecture

## Current Version

v0.2

---

## High-Level Architecture

                User
                  │
                  ▼
              main.py
                  │
                  ▼
             Sentinel
                  │
        ┌─────────┴─────────┐
        │                   │
        ▼                   ▼
    Memory Module      Gemini LLM
        │
        ▼
   memory.json

---

## Module Responsibilities

### main.py

Purpose:
- Starts Sentinel
- Takes user input
- Displays Sentinel's response

---

### sentinel.py

Purpose:
- Acts as the central brain.
- Decides how to process every user request.

Future responsibilities:
- Memory
- Planning
- Robot control
- Vision
- Voice
- LLM routing

---

### llm.py

Purpose:
- Communicates with Gemini API.
- Sends prompts.
- Receives responses.

---

### memory.py

Purpose:
- Reads memory.json
- Stores user information
- Retrieves stored information
- Updates memory

---

### memory.json

Purpose:
Persistent storage for Sentinel.

Example:

{
    "name": "Parivesh",
    "favorite_color": "Sky Blue"
}

---

## Future Architecture

                    User
                      │
                      ▼
                 Sentinel
                      │
     ┌────────┬────────┬────────┬────────┐
     │        │        │        │
     ▼        ▼        ▼        ▼
 Memory   Planner    Vision   Robot
     │        │        │        │
     └────────┴────────┴────────┘
                  │
                  ▼
                 LLM
