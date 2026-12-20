# AI-Based-Smart-Waste-Segregation-Bin
AI-powered smart waste segregation system using CNN, OpenCV, Python, Arduino Uno and servo motors to automatically classify and separate biodegradable and non-biodegradable waste.
# ♻️ AI-Based Smart Waste Segregation Bin

### An Intelligent Waste Management System Using Artificial Intelligence

## 📌 Project Overview

The **AI-Based Smart Waste Segregation Bin** is an intelligent waste management system that automatically identifies and segregates waste into biodegradable and non-biodegradable categories using Artificial Intelligence and Image Processing.

The system uses a laptop camera to capture waste images, and a trained Convolutional Neural Network (CNN) model classifies the waste. Based on the prediction, an Arduino Uno controls servo motors to automatically open the appropriate bin lid.

This project aims to reduce manual effort, promote proper waste segregation, and contribute to a cleaner and eco-friendly environment.

## 🎯 Objectives

- Automate the process of waste segregation.
- Identify biodegradable and non-biodegradable waste using AI.
- Reduce manual waste handling.
- Control bin lids automatically using servo motors.
- Promote sustainable waste management practices.

## 🛠️ Technologies Used

**Programming Languages**
- Python
- Arduino C/C++

**Libraries and Frameworks**
- TensorFlow / Keras
- OpenCV
- NumPy
- PySerial

**Hardware Components**
- Laptop Camera
- Arduino Uno
- Servo Motors
- Jumper Wires
- Waste Segregation Bin

**Development Tools**
- Visual Studio Code
- Arduino IDE
- Python

## ⚙️ System Architecture

The project follows the below workflow:

1. Laptop Camera – Captures the waste image.
2. OpenCV Image Processing – Processes and resizes the image to 128 × 128 pixels.
3. Trained CNN Model – Analyses the captured image.
4. Waste Classification – Predicts the waste category.
5. Python Serial Communication – Sends the classification command.
6. Arduino Uno – Receives and processes the command.
7. Servo Motor Control – Activates the appropriate motor.
8. Waste Segregation – Opens the corresponding biodegradable or non-biodegradable bin.

## 🔄 Working Principle

1. Place a waste item in front of the laptop camera.
2. The camera captures the image in real time.
3. OpenCV processes the captured image.
4. The trained CNN model predicts the waste category.
5. Python sends the corresponding command to Arduino Uno through serial communication.
6. Arduino activates the appropriate servo motor.
7. The selected bin lid opens automatically.
8. After waste disposal, the lid closes.

## ✨ Key Features

- AI-based real-time waste classification.
- Automatic biodegradable and non-biodegradable segregation.
- CNN-based image recognition.
- Automated servo motor control.
- Arduino-based hardware integration.
- Cost-effective and beginner-friendly implementation.

## 🌍 Applications

- Homes and residential areas.
- Schools and colleges.
- Offices and workplaces.
- Shopping malls and supermarkets.
- Public places and parks.
- Railway stations and bus terminals.

## 🚀 Future Enhancements

- Integration of additional waste categories such as medical waste, metal and plastic.
- ESP32-CAM-based standalone operation.
- Ultrasonic sensors for waste-level monitoring.
- LCD display for classification results.
- IoT-based waste monitoring system.
  
## 📂 Dataset

The dataset used in this project consists of images from two waste categories:

- **Biodegradable Waste**
- **Non-Biodegradable Waste**

These images are used to train the CNN model for accurate waste classification.

https://drive.google.com/drive/folders/1pG-jk3qIQdo75c8W3AUzpc_KGw47N6Vh?usp=sharing

## 👩‍💻 Project Team

**Department of Artificial Intelligence and Data Science**

Saveetha Engineering College, Chennai.

- Aarthi B - 212225230001
- Akashini V - 212225230009
- Bushpika C - 212225230038
- Sowndharya S - 212225220100
- Vinutha V - 212225230306

## 🎓 Conclusion

The AI-Based Smart Waste Segregation Bin demonstrates how Artificial Intelligence, Image Processing and Automation can be combined to develop a smart and efficient waste management solution. By automatically identifying and segregating waste, the system helps reduce human effort and encourages environmentally responsible waste disposal.

---

**♻️ Smart Technology for a Cleaner Tomorrow!**
