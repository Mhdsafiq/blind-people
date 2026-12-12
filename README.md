# AI Blind Assistant

A real-time AI-powered assistant for visually impaired users. It uses a camera feed with **object detection** (navigation mode) and **text reading** (reading mode), controlled entirely by **voice commands**.

---

## Features

- **Navigation Mode** – Detects objects using YOLOv10, estimates distance, and announces object name, distance, and direction via speech.
- **Reading Mode** – Reads text from the camera feed using EasyOCR and speaks it aloud.
- **Voice Control** – Switch between modes or stop/exit the system using voice commands (powered by Google Speech Recognition).
- **Text-to-Speech** – All feedback is spoken aloud using pyttsx3.

---

## Project Prototype

The project was developed as an assistive wearable concept for object detection and spoken guidance. The prototype photo shows the camera module, ultrasonic sensing hardware, and the wearable assembly.

![AI Blind Assistant hardware prototype](images/hardware-prototype.webp)

---

## Project Showcase & Achievements

### SRISHTI 2025 – Project Exhibition

The project, titled **“Object Detection & Learning Assistant for Blinds,”** was presented at the SRISHTI 2025 exhibition at Sethu Institute of Technology.

![Project team at the SRISHTI 2025 exhibition](images/team-exhibition.webp)

### Project Presentation

A photograph from the project's presentation and recognition event.

![Project presentation and recognition moment](images/project-showcase.webp)

### Technology Whiz Award 2024–2025

The award plaque recognizes **Mohammed Safiq A**, CSE (AIML) Department, Sethu Institute of Technology, with the **Technology Whiz Award 2024–2025**.

![Technology Whiz Award 2024–2025 presented to Mohammed Safiq A](images/technology-whiz-award.webp)

---

## Requirements

- Python 3.8+
- A working microphone
- A working camera (built-in or USB)
- Internet connection (required for Google Speech Recognition)

---

## Setup

### 1. Clone or copy the project

Copy the entire project folder to the new laptop.

### 2. Install Python dependencies

```bash
pip install -r requirements.txt
```

> **Note (Windows):** If `PyAudio` fails to install, download the `.whl` file from [here](https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio) and install it manually:
> ```bash
> pip install PyAudio‑0.2.14‑cpXX‑cpXX‑win_amd64.whl
> ```

### 3. Download the YOLO model

Make sure `yolov10m.pt` is in the project folder. It will auto-download the first time you run the script if not present.

---

## Usage

```bash
python main.py
```

### Voice Commands

| Command         | Action                        |
|-----------------|-------------------------------|
| **navigation**  | Start navigation mode         |
| **reading**     | Start reading mode            |
| **stop**        | Stop current mode             |
| **exit**        | Shut down the system          |

Press **`q`** on the camera window to quit.

---

## Project Structure

```
blind-people/
├── images/
│   ├── hardware-prototype.webp
│   ├── team-exhibition.webp
│   ├── project-showcase.webp
│   └── technology-whiz-award.webp
├── main.py              # Main application
├── requirements.txt     # Python dependencies
├── yolov10m.pt          # YOLO object detection model
└── README.md            # This file
```

---

## Troubleshooting

| Issue | Fix |
|-------|-----|
| `PyAudio` install fails | Install via `.whl` file (see Setup step 2) |
| "Speech recognition service unavailable" | Check your internet connection |
| Camera not opening | Try changing `CAMERA_URL = 0` to `1` in `main.py` |
| No speech output | Ensure speakers/headphones are connected |
