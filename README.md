# KIKO Gesture Control

![demo](demo.png)

Control selected computer actions using hand gestures detected by your webcam.

This project uses Python and computer vision to find a hand in the camera image and count how many fingers are held up. The script then runs the action mapped to that count.

> **Note:** the mapping lives in `hand_control.py`. The table below describes the script in this repository. If you change the mapping in the code, update the table with it.

## What does this project do?

1. Opens the webcam.
2. Detects the hand in the camera image and draws its landmarks.
3. Counts the fingers held up.
4. Runs the computer action mapped to that count.

## Gesture and action guide

| Fingers up | On-screen label | Computer action |
| --- | --- | --- |
| 0 | STOP | Nothing is launched |
| 1 | NOTEPAD | Opens Notepad (`notepad.exe`) |
| 2 | BROWSER | Opens google.com in your default browser |
| 3 | CALCULATOR | Opens Calculator (`calc.exe`) |
| 4 or 5 | STANDBY | Nothing is launched |

- The finger count and the current command are drawn at the top of the camera window.
- A command fires when the gesture changes, and the same command can fire again only after 3 seconds, so holding one gesture does not open windows over and over.
- The thumb is counted from its horizontal position, which works best with a right hand facing the camera.

## Requirements

- Windows computer (the setup instructions below are for Windows)
- Python 3.9 to 3.12 (MediaPipe 0.10.21 ships wheels for these versions only)
- Webcam
- Internet connection for installing Python packages
- The model file `hand_landmarker.task`, which must sit next to `hand_control.py`

## Project files

| File | Purpose |
| --- | --- |
| `hand_control.py` | Main Python program |
| `requirements.txt` | Python packages needed by the project |
| `hand_landmarker.task` | Hand-detection model loaded by the script |
| `demo.png` | Screenshot of the program running |

## Installation (Windows)

### 1. Install Python

Install Python 3.12 from https://www.python.org/downloads/ and tick **Add Python to PATH** during setup. If you use the `py` launcher instead, `py -3.12` works everywhere `python` is used below.

### 2. Download the project

On GitHub, click **Code > Download ZIP**, then extract the ZIP file.

Or clone the repository:

```bash
git clone https://github.com/kikokareem880-sketch/kiko-gesture-control.git
```

Open Command Prompt or PowerShell inside the project folder.

### 3. (Recommended) Create a virtual environment

```bash
py -3.12 -m venv .venv
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

The versions in `requirements.txt` are a set that installs and runs together. MediaPipe already installs `opencv-contrib-python`, which provides the `cv2` module this script imports, so do not also install `opencv-python`: both packages own `cv2` and having both installed breaks the import.

### 5. Check the model file

`hand_control.py` loads `hand_landmarker.task` from the project folder. Keep it next to the script, otherwise the program stops at start-up.

## Run the project

```bash
python hand_control.py
```

or with the launcher:

```bash
py hand_control.py
```

Keep the webcam connected and allow camera access when Windows asks.

Press **Q** in the camera window to quit. If the window does not respond, press `Ctrl+C` in the terminal.

## Troubleshooting

- **`ModuleNotFoundError`:** activate the virtual environment and run `pip install -r requirements.txt`.
- **`cv2` will not import:** you probably have both `opencv-python` and `opencv-contrib-python` installed. Run `pip uninstall opencv-python` and keep the contrib package MediaPipe installed.
- **Camera does not open:** close other apps using the webcam, check the Windows camera permission, and if the machine has more than one camera change `cv2.VideoCapture(0, cv2.CAP_DSHOW)` to `1`.
- **Model file not found:** check that `hand_landmarker.task` is in the project folder next to `hand_control.py`.
- **Gestures are not detected reliably:** improve the lighting, keep the whole hand inside the frame, and remember the thumb count assumes a right hand facing the camera.
- **A computer action does not work:** the script launches Notepad, Calculator and the default browser, so check that those exist on your machine and check the mapping in `hand_control.py`.

## Safety and privacy

- Review the code before running it. It opens programs on your computer.
- Do not run it while working on important unsaved files.
- The camera frames are processed in memory and shown in a window; the script does not save images or video.
- Do not place passwords, access tokens or private files where the script could act on them.

## Author

**KIKO**

A computer-vision and human-computer-interaction project.

## License

Released under the MIT license, see `LICENSE`.
