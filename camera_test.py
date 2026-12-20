
import cv2

# Open laptop camera
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Camera not detected!")
    exit()

print("Camera opened successfully!")
print("Press Q to close camera")

while True:
    ret, frame = cap.read()

    if not ret:
        print("Cannot read camera!")
        break

    cv2.imshow("SmartBin Camera Test", frame)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('q') or cv2.getWindowProperty(
        "SmartBin Camera Test",
        cv2.WND_PROP_VISIBLE
    ) < 1:
        break

# Release camera
cap.release()
cv2.destroyAllWindows()
cv2.waitKey(1)

print("Camera closed successfully!")
