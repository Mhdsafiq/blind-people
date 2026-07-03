import cv2
import easyocr
import numpy as np
import pyttsx3
import threading
import difflib
import speech_recognition as sr
from ultralytics import YOLO
import time
import queue

# -----------------------------
# SETTINGS
# -----------------------------
#CAMERA_URL = 0
#CAMERA_URL = "http://10.109.228.163:81/stream"
CAMERA_URL = 0
# -----------------------------
# LOAD AI MODELS
# -----------------------------
print("Loading AI models...")

model = YOLO("yolov10m.pt")

reader = easyocr.Reader(['en'], gpu=False)

recognizer = sr.Recognizer()
mic = sr.Microphone()

print("Models Loaded")

# -----------------------------
# TEXT TO SPEECH
# -----------------------------
engine = pyttsx3.init()
engine.setProperty('rate',150)

is_speaking = False

def speak_text(text):

    global is_speaking

    if not is_speaking:

        is_speaking = True

        print("AI:",text)

        engine.say(text)
        engine.runAndWait()

        is_speaking = False


# -----------------------------
# SYSTEM MODE
# -----------------------------
mode = None

# -----------------------------
# VOICE LISTENER
# -----------------------------
def voice_listener():

    global mode

    speak_text("Please say navigation mode or reading mode")

    while True:

        try:

            with mic as source:

                recognizer.adjust_for_ambient_noise(source, duration=0.5)
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)

            command = recognizer.recognize_google(audio).lower()

            print("Voice:", command)

            if "navigation" in command:

                mode = "nav"
                speak_text("Starting navigation mode")

            elif "reading" in command:

                mode = "read"
                speak_text("Starting reading mode")

            elif "stop" in command:

                mode = None
                speak_text("Mode stopped. Say navigation or reading")

            elif "exit" in command:

                speak_text("Stopping system")
                exit()

        except sr.WaitTimeoutError:
            pass

        except sr.UnknownValueError:
            pass

        except sr.RequestError:
            print("Speech recognition service unavailable")
            pass


# -----------------------------
# DISTANCE ESTIMATION
# -----------------------------
def estimate_distance(box_height):

    focal_length = 600
    real_height = 1.7

    if box_height == 0:
        return 0

    distance = (real_height * focal_length) / box_height

    return round(distance,1)


# -----------------------------
# NAVIGATION MODE
# -----------------------------
def navigation_mode(frame):

    results = model(frame)

    h,w,_ = frame.shape

    for r in results:

        for box in r.boxes:

            x1,y1,x2,y2 = map(int,box.xyxy[0])    

            cls = int(box.cls[0])
            label = model.names[cls]

            center_x = (x1+x2)//2

            if center_x < w/3:
                direction = "left"
            elif center_x > 2*w/3:
                direction = "right"
            else:
                direction = "center"

            box_height = y2-y1

            distance = estimate_distance(box_height)

            msg = f"{label} {distance} meters {direction}"

            cv2.rectangle(frame,(x1,y1),(x2,y2),(0,255,0),2)

            cv2.putText(frame,msg,(x1,y1-10),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.5,(0,255,0),2)

            if not is_speaking:

                threading.Thread(
                    target=speak_text,
                    args=(msg,),
                    daemon=True
                ).start()

    return frame


# -----------------------------
# READING MODE
# -----------------------------
threshold = 0.5
last_read_text = ""

def reading_mode(frame):

    global last_read_text

    text_ = reader.readtext(frame)

    frame_text = ""

    for t in text_:

        bbox,text,score = t

        if score > threshold:

            pt1 = (int(bbox[0][0]), int(bbox[0][1]))
            pt2 = (int(bbox[2][0]), int(bbox[2][1]))

            cv2.rectangle(frame,pt1,pt2,(0,255,0),3)

            cv2.putText(frame,text,pt1,
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.6,(255,0,0),2)

            frame_text += text + " "

    if frame_text.strip() and not is_speaking:

        similarity = difflib.SequenceMatcher(
            None,
            frame_text,
            last_read_text
        ).ratio()

        if similarity < 0.8:

            last_read_text = frame_text

            threading.Thread(
                target=speak_text,
                args=(frame_text,),
                daemon=True
            ).start()

    return frame


# -----------------------------
# CAMERA START
# -----------------------------
cap = cv2.VideoCapture(CAMERA_URL)

# start voice listener thread
threading.Thread(
    target=voice_listener,
    daemon=True
).start()


# -----------------------------
# MAIN LOOP
# -----------------------------
while True:

    ret,frame = cap.read()

    if not ret:
        print("Camera error")
        break

    if mode == "nav":

        frame = navigation_mode(frame)

    elif mode == "read":

        frame = reading_mode(frame)

    else:

        cv2.putText(
            frame,
            "Say: Navigation Mode or Reading Mode",
            (50,50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0,255,255),
            2
        )

    cv2.imshow("AI Blind Assistant",frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


cap.release()
cv2.destroyAllWindows()