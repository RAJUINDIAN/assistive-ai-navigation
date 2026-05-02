import cv2

print("Testing camera...")

cap = cv2.VideoCapture(2)

if not cap.isOpened():
    print("❌ Camera not opening")
else:
    print("✅ Camera opened successfully")

while cap.isOpened():
    ret, frame = cap.read()
    
    if not ret:
        print("❌ Failed to grab frame")
        break

    cv2.imshow("Camera Test", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()