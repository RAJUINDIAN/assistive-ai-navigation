import time

last_spoken_time = {}
COOLDOWN = 4  # seconds (increase = less talking)

IMPORTANT_OBJECTS = ["person", "car", "bicycle", "motorbike", "bus", "truck"]


def process_detection(label, direction, distance, speak):

    global last_spoken_time

    current_time = time.time()
    key = f"{label}_{direction}"

    # 🔥 Only focus on important objects
    if label not in IMPORTANT_OBJECTS:
        return

    # 🚨 HIGH PRIORITY ALERT
    if distance == "very close":
        message = f"Warning! {label} {direction}, very close"
        print("Speaking:", message)
        speak(message)
        last_spoken_time[key] = current_time
        return

    # 🧠 Cooldown logic (prevents spam)
    if key in last_spoken_time:
        if current_time - last_spoken_time[key] < COOLDOWN:
            return

    # ✅ Normal message
    message = f"{label} {direction}, {distance}"
    print("Speaking:", message)
    speak(message)

    last_spoken_time[key] = current_time