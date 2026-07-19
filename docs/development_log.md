# Sentinel Development Log

---

# Version 0.1 - Foundation

## Date
Before 16 July 2026

## Completed

### Raspberry Pi
- Installed Raspberry Pi OS
- Enabled SSH
- Connected Raspberry Pi to Wi-Fi
- Configured Raspberry Pi as Sentinel's brain

### Python
- Created Python virtual environment (.venv)
- Installed required Python packages
- Learned why virtual environments are required

### Git
- Initialized Git repository
- Created GitHub repository
- Configured SSH authentication
- Successfully pushed project to GitHub

### Gemini Integration
- Generated Gemini API key
- Connected Sentinel to Gemini API
- Stored API key securely using .env
- Removed secrets from source code

### Software Architecture
Created initial project structure.

Current architecture:

User
    ↓
main.py
    ↓
Sentinel
    ↓
Gemini

---

# Version 0.2 - Intelligent Memory

## Date
16 July 2026

## Goal

Transform Sentinel from a chatbot into an intelligent assistant by introducing a dedicated memory system.

### Planned

- Improve memory.py
- Refactor memory functions
- Teach Sentinel to save user information
- Teach Sentinel to answer from memory
- Use Gemini only when memory cannot answer

### Status

In Progress

---

## Next Session

Finish memory.py and modify Sentinel.think() so it decides whether to:
1. Store information
2. Retrieve information
3. Ask Gemini
