
import cv2
import numpy as np
import tensorflow as tf
import serial
import time

# 1. Load model
model = tf.keras.models.load_model("smartbin_model.keras")

classes = ["biodegradable", "non_biodegradable"]

# 2. Check model
if model.output_shape[-1] != 2:
    print("Model must have 2 classes!")
    exit()

print("Classes:", classes)

arduino = None
cap = None

try:
    # 3. Arduino connection
    arduino = serial.Serial("COM3", 9600, timeout=1)
    time.sleep(2)

    print("Arduino Connected!")

    # 4. Camera connection
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Camera not detected!")
        exit()

    print("Camera Started!")
    print("Show waste in front of camera")
    print("Press Q to quit")

    last_label = ""
    count = 0
    sent = False

    while True:

        ret, frame = cap.read()

        if not ret:
            print("Camera error!")
            break

        # 5. Image preprocessing
        img = cv2.resize(frame, (128, 128))
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        img = img.astype("float32")
        img = np.expand_dims(img, axis=0)

        # 6. Prediction
        prediction = model.predict(img, verbose=0)[0]

        index = int(np.argmax(prediction))
        label = classes[index]
        confidence = float(prediction[index]) * 100

        print(
            f"Prediction: {label} | "
            f"Confidence: {confidence:.1f}%"
        )

        # 7. Display prediction
        cv2.putText(
            frame,
            f"{label}: {confidence:.1f}%",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

        # 8. Stable detection
        if confidence >= 80:

            if label == last_label:
                count += 1
            else:
                last_label = label
                count = 1
                sent = False

            if count >= 10 and not sent:

                if label == "biodegradable":
                    arduino.write(b'B')
                    arduino.flush()
                    print("BIODEGRADABLE BIN OPENED")

                elif label == "non_biodegradable":
                    arduino.write(b'N')
                    arduino.flush()
                    print("NON-BIODEGRADABLE BIN OPENED")

                sent = True

        else:
            count = 0
            last_label = ""
            sent = False

        # 9. Show camera
        cv2.imshow("SMARTBIN AI DETECTION", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

finally:

    # 10. Close camera
    if cap is not None:
        cap.release()

    cv2.destroyAllWindows()

    # 11. Close Arduino
    if arduino is not None and arduino.is_open:
        arduino.close()

    print("SMARTBIN CLOSED!")
