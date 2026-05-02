import cv2
from ultralytics import YOLO
from logic import process_detection

# Load YOLO model
model = YOLO("yolov8n.pt")

def start_detection(speak):

    # 🔥 PHONE CAMERA URL (CHANGE IP IF NEEDED)
    phone_url = "http://192.168.6.230:8080/video"

    print("🚀 Starting camera...")

    # 🔥 Try Phone Camera (IMPORTANT: FFMPEG backend)
    cap = cv2.VideoCapture(phone_url, cv2.CAP_FFMPEG)

    # 🔁 Fallback to laptop camera
    if not cap.isOpened():
        print("❌ Phone camera failed, switching to laptop camera...")
        cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    else:
        print("✅ Phone camera connected!")

    print("🎥 Camera started successfully")

    while True:
        ret, frame = cap.read()

        if not ret:
            print("⚠️ Failed to get frame")
            break

        # YOLO Detection
        results = model(frame)

        for r in results:
            for box in r.boxes:

                cls = int(box.cls[0])
                label = model.names[cls]

                x1, y1, x2, y2 = map(int, box.xyxy[0])

                # Draw box
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0,255,0), 2)
                cv2.putText(frame, label, (x1, y1-10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0,255,0), 2)

                # Direction logic
                center_x = (x1 + x2) // 2
                width = frame.shape[1]

                if center_x < width // 3:
                    direction = "left"
                elif center_x < 2 * width // 3:
                    direction = "center"
                else:
                    direction = "right"

                # Distance logic (simple approximation)
                area = (x2 - x1) * (y2 - y1)

                if area > 50000:
                    distance = "very close"
                elif area > 20000:
                    distance = "close"
                else:
                    distance = "far"

                # 🔊 Send to voice system
                process_detection(label, direction, distance, speak)

        # Show output
        cv2.imshow("Assistive AI", frame)

        # ESC to exit
        if cv2.waitKey(1) == 27:
            break

    cap.release()
    cv2.destroyAllWindows()