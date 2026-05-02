import pyttsx3

engine = pyttsx3.init()

# Adjust voice speed (optional)
engine.setProperty('rate', 150)

def speak(text):
    try:
        engine.stop()  # prevents overlapping speech
        engine.say(text)
        engine.runAndWait()
    except Exception as e:
        print("Voice error:", e)