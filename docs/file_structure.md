# Sentinel File Structure

## Root Directory

main.py
- Starts Sentinel
- Creates the Sentinel object
- Handles the user interface

README.md
- Project overview

requirements.txt
- Python dependencies

---

## brain/

### sentinel.py

Purpose:
Central brain of Sentinel.

Responsibilities:
- Process every user request
- Decide whether to use memory or Gemini
- (Future) Call planner, robot, vision and voice modules.

---

### llm.py

Purpose:
Communicates with Gemini.

Functions:
- ask_llm(prompt)

---

### memory.py

Purpose:
Handles all memory operations.

Functions:
- load_memory()
- save_memory_file()
- set_memory()
- get_memory()
- delete_memory()
- show_memory()

---

## config/

config.py

Purpose:
Loads configuration values such as:

- Gemini API Key
- Model Name
- Robot Name

---

## memory/

memory.json

Purpose:
Stores long-term memory.

Example:

{
    "name": "Parivesh"
}

---

## docs/

Project documentation.

Contains:

- development_log.md
- architecture.md
- roadmap.md
- file_structure.md

---

## robot/

Reserved for robot control.

Future:

- STM32 communication
- Motor control

---

## vision/

Reserved for computer vision.

Future:

- Camera
- Object detection

---

## voice/

Reserved for voice interaction.

Future:

- Speech-to-Text
- Text-to-Speech

---

## tests/

Unit tests for Sentinel.
