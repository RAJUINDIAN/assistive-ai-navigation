import streamlit as st
import cv2
from ultralytics import YOLO
from voice import speak
import time

# Load YOLO model
model = YOLO("yolov8n.pt")

st.set_page_config(page_title="Assistive AI", layout="wide")

st.title("🧠 Assistive AI Navigation System")
st.markdown("Helping visually impaired people navigate safely 🚶‍♂️")

# Sidebar controls
st.sidebar.header("🎮 Controls")
start = st.sidebar.button("▶ Start Camera")
stop = st.sidebar.button("⏹ Stop Camera")
voice_toggle = st.sidebar.checkbox("🔊 Voice Alerts", value=True)

# 📱 IP Webcam URL (IMPORTANT: must end with /video)
url = "http://192.168.6.230:8080/video"   # 🔁 change if IP changes

# Display window
frame_window = st.image([])

# Status box
status = st.sidebar.empty()

if start:
    cap = cv2.VideoCapture(url)

    if not cap.isOpened():
        status.error("❌ Cannot connect to phone camera")
    else:
        status.success("📱 Phone camera connected!")

    last_spoken = ""
    frame_count = 0

    while True:
        ret, frame = cap.read()

        if not ret:
            st.warning("⚠️ No frame received")
            break

        # ⚡ SPEED BOOST 1: Skip frames
        frame_count += 1
        if frame_count % 3 != 0:
            continue

        # ⚡ SPEED BOOST 2: Resize frame
        frame = cv2.resize(frame, (640, 480))

        # ⚡ SPEED BOOST 3: Faster YOLO
        results = model(frame, imgsz=320, conf=0.5)

        for r in results:
            for box in r.boxes:
                cls = int(box.cls[0])
                label = model.names[cls]

                x1, y1, x2, y2 = map(int, box.xyxy[0])

                # Draw bounding box
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                cv2.putText(frame, label, (x1, y1 - 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

                # 📍 Position logic
                center_x = (x1 + x2) // 2
                width = frame.shape[1]

                if center_x < width * 0.33:
                    position = "left"
                elif center_x < width * 0.66:
                    position = "center"
                else:
                    position = "right"

                message = f"{label} on {position}"

                # 🔊 Smart voice (no repetition spam)
                if voice_toggle and message != last_spoken:
                    speak(message)
                    last_spoken = message

        # Convert frame for Streamlit
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        frame_window.image(frame)

        # ⚡ SPEED BOOST 4: Smooth UI
        time.sleep(0.03)

        if stop:
            break

    cap.release()
    status.warning("🛑 Camera stopped")