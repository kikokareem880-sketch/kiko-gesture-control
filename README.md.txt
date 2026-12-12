# KIKO Gesture Control

Control a few computer actions with hand gestures seen by your webcam.

## How it works

`hand_control.py` opens the webcam with OpenCV, flips the picture so it works like a mirror, and sends each frame to the MediaPipe Hand Landmarker. The model returns 21 hand landmarks for one hand.

The script counts how many fingers are up:

- the thumb counts when its tip is to the left of the thumb joint (the code says this works best with the right hand)
- the other four fingers count when the fingertip is higher in the picture than the knuckle below it

The finger count becomes a command, shown at the top of the window. The hand skeleton is drawn in green, and the joints are red dots.

Only the counts 1, 2 and 3 open something. To avoid opening the same app over and over, a command runs again only when the gesture changes, or after 3 seconds have passed. So if you hold one finger up, Notepad opens again every 3 seconds.

Press `q` in the video window to stop the program.

## Gestures

| Fingers up | Command | What happens |
|---|---|---|
| 0 | STOP | Nothing. The label is shown only. |
| 1 | NOTEPAD | Opens Notepad (`notepad.exe`) |
| 2 | BROWSER | Opens google.com in your default browser |
| 3 | CALCULATOR | Opens Calculator (`calc.exe`) |
| 4 or 5 | STANDBY | Nothing. The label is shown only. |

4 and 5 fingers give the same result, because every count of 4 or more is STANDBY.

## Requirements

- Windows. The script starts `notepad.exe` and `calc.exe`, and uses the DirectShow camera backend (`cv2.CAP_DSHOW`).
- Python 3.
- A webcam.
- Python packages: `opencv-python` and `mediapipe`. These are the two outside packages the script imports. `time`, `subprocess` and `webbrowser` are part of Python.
- The model file `hand_landmarker.task`, in the same folder as the script.

`requirements.txt` also lists `numpy` and `pyautogui`. The script does not use them.

## How to run

The script needs the MediaPipe model file. Download it once and keep it in the project folder as `hand_landmarker.task`, because that is the name the script loads.

1. Download the project and install the packages:

```
git clone https://github.com/kikokareem880-sketch/kiko-gesture-control.git
cd kiko-gesture-control
pip install -r requirements.txt
```

2. Download the model (about 7.5 MB) into the project folder:

```
curl -o hand_landmarker.task https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task
```

Or open that link in a browser and save the file as `hand_landmarker.task` in the project folder.

3. Run it:

```
python hand_control.py
```

Keep the camera connected and allow camera access if Windows asks. If the camera is not found, the script prints `ERROR: Camera not found!` and exits.
