
import cv2
import os

# Dataset folders
categories = ["biodegradable", "non_biodegradable"]

for category in categories:
    os.makedirs("dataset/" + category, exist_ok=True)

# Select category
print("1 - Biodegradable")
print("2 - Non-Biodegradable")

choice = input("Enter category (1 or 2): ")

if choice == "1":
    category = "biodegradable"
elif choice == "2":
    category = "non_biodegradable"
else:
    print("Invalid choice!")
    exit()

folder = "dataset/" + category

cap = cv2.VideoCapture(0)

count = len(os.listdir(folder))

print("Press SPACE to capture image")
print("Press Q to exit")

while True:
    ret, frame = cap.read()

    if not ret:
        print("Camera not detected!")
        break

    cv2.putText(frame, f"{category}: {count}",
                (20, 40), cv2.FONT_HERSHEY_SIMPLEX,
                0.8, (0, 255, 0), 2)

    cv2.imshow("SmartBin Dataset Capture", frame)

    key = cv2.waitKey(1) & 0xFF

    if key == ord(' '):
        filename = os.path.join(
            folder, f"image_{count}.jpg"
        )
        cv2.imwrite(filename, frame)
        count += 1
        print("Saved:", filename)

    elif key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
cv2.waitKey(1)
