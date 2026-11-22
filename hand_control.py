import cv2
import mediapipe as mp
import time
import subprocess
import webbrowser

# =========================
# KIKO GESTURE CONTROL
# =========================

MODEL_PATH = "hand_landmarker.task"

BaseOptions = mp.tasks.BaseOptions
HandLandmarker = mp.tasks.vision.HandLandmarker
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
RunningMode = mp.tasks.vision.RunningMode

options = HandLandmarkerOptions(
    base_options=BaseOptions(model_asset_path=MODEL_PATH),
    running_mode=RunningMode.VIDEO,
    num_hands=1
)

# Open camera
camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not camera.isOpened():
    print("ERROR: Camera not found!")
    raise SystemExit

# Count raised fingers
def count_fingers(hand):
    fingers = 0

    # Thumb (works best with right hand)
    if hand[4].x < hand[3].x:
        fingers += 1

    # Index, middle, ring, pinky
    tips = [8, 12, 16, 20]
    pips = [6, 10, 14, 18]

    for tip, pip in zip(tips, pips):
        if hand[tip].y < hand[pip].y:
            fingers += 1

    return fingers

last_command = None
last_time = 0
cooldown = 3

try:
    with HandLandmarker.create_from_options(options) as detector:

        while True:
            success, frame = camera.read()

            if not success:
                print("Camera read error")
                break

            frame = cv2.flip(frame, 1)

            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

            mp_image = mp.Image(
                image_format=mp.ImageFormat.SRGB,
                data=rgb
            )

            timestamp = time.monotonic_ns() // 1_000_000

            result = detector.detect_for_video(
                mp_image, timestamp
            )

            message = "Show your hand"

            if result.hand_landmarks:

                hand = result.hand_landmarks[0]
                fingers = count_fingers(hand)

                if fingers == 0:
                    command = "STOP"
                elif fingers == 1:
                    command = "NOTEPAD"
                elif fingers == 2:
                    command = "BROWSER"
                elif fingers == 3:
                    command = "CALCULATOR"
                else:
                    command = "STANDBY"

                message = f"Fingers: {fingers} | {command}"

                now = time.time()

                if command in ["NOTEPAD", "BROWSER", "CALCULATOR"]:

                    if command != last_command or now - last_time >= cooldown:

                        try:
                            if command == "NOTEPAD":
                                subprocess.Popen(["notepad.exe"])

                            elif command == "BROWSER":
                                webbrowser.open("https://www.google.com")

                            elif command == "CALCULATOR":
                                subprocess.Popen(["calc.exe"])

                            print("Executed:", command)

                        except Exception as error:
                            print("Launch error:", error)

                        last_command = command
                        last_time = now

                else:
                    last_command = command

                # Draw hand landmarks
                h, w, _ = frame.shape

                connections = [
                    (0,1),(1,2),(2,3),(3,4),
                    (0,5),(5,6),(6,7),(7,8),
                    (5,9),(9,10),(10,11),(11,12),
                    (9,13),(13,14),(14,15),(15,16),
                    (13,17),(17,18),(18,19),(19,20),
                    (0,17)
                ]

                points = []

                for landmark in hand:
                    x = int(landmark.x * w)
                    y = int(landmark.y * h)
                    points.append((x, y))

                for start, end in connections:
                    cv2.line(
                        frame, points[start], points[end],
                        (0, 255, 0), 2
                    )

                for point in points:
                    cv2.circle(
                        frame, point, 5, (0, 0, 255), -1
                    )

            # Display command
            cv2.rectangle(frame, (0, 0), (frame.shape[1], 65), (30, 30, 30), -1)

            cv2.putText(
                frame, message,
                (15, 42),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8, (0, 255, 255), 2
            )

            cv2.imshow("KIKO Gesture Control", frame)

            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

finally:
    camera.release()
    cv2.destroyAllWindows()
    print("KIKO Gesture Control stopped.")