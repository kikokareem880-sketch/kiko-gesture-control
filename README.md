[README-.md](https://github.com/user-attachments/files/35223766/README-.md)
# KIKO Gesture Control
![demo](demo.png)

Control selected computer actions using hand gestures detected by your webcam.

This project uses Python and computer-vision tools to detect a hand and interpret its gestures. The Python script then performs the actions programmed for each gesture.

> **Important:** The gestures and actions available depend on the mappings inside `hand_control.py`. Check the code before using it, and update the table below so it matches the actions in your current version.

## What does this project do?

1. Opens the webcam.
2. Detects the hand in the camera image.
3. Identifies the gesture logic implemented in the script.
4. Executes the corresponding computer action.

## Requirements

- Windows computer (the setup instructions below are for Windows)
- Python installed
- Webcam
- Internet connection for installing Python packages
- The model file `hand_landmarker.task` if the script loads this file

## Project files

| File | Purpose |
|---|---|
| `hand_control.py` | Main Python program |
| `requirements.txt` | Python packages needed by the project |
| `hand_landmarker.task` | Hand-detection model, if used by the script |

## Installation (Windows)

### 1. Install Python

Install Python from the official website: https://www.python.org/downloads/

During installation, enable **Add Python to PATH**.

### 2. Download the project

On GitHub, click **Code → Download ZIP**, then extract the ZIP file.

Or clone the repository if Git is installed:

```bash
git clone YOUR_REPOSITORY_URL
```

Open Command Prompt or PowerShell inside the project folder.

### 3. (Recommended) Create a virtual environment

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 5. Check the model file

If the program uses `hand_landmarker.task`, place it in the path expected by `hand_control.py`. If the model is missing, the program may fail to start.

## Run the project

From the project folder, run:

```bash
python hand_control.py
```

Keep the webcam connected and allow camera access when Windows asks.

To stop the program, use the exit method implemented in the script or close its camera window. If the program does not close normally, press `Ctrl+C` in the terminal.

## Gesture and action guide

Fill in this table with the **actual mappings from your code** so users know exactly what each gesture does.

| Gesture | Computer action |
|---|---|
| Add the gesture from your code | Add its programmed action |
| Add the gesture from your code | Add its programmed action |

## Troubleshooting

- **`ModuleNotFoundError`:** Activate the virtual environment and run `pip install -r requirements.txt`.
- **Camera does not open:** Close other apps using the webcam and check Windows camera permissions.
- **Model file not found:** Check that `hand_landmarker.task` exists at the path specified in the script.
- **Gestures are not detected reliably:** Improve lighting, keep your hand inside the camera frame, and check the detection settings in the code.
- **A computer action does not work:** Check the gesture-to-action mapping and the permissions required by that action.

## Safety and privacy

- Review the code before running it. It may control your mouse or keyboard.
- Do not run it while working on important unsaved files.
- The webcam is used for gesture detection. Explain any image/video storage in this section if your code saves camera data.
- Never upload passwords, access tokens, private files, or unrelated personal information.

## Author

**KIKO**

A computer-vision and human-computer-interaction project.
