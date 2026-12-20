
import serial
import time

# Connect Arduino
arduino = serial.Serial("COM3", 9600, timeout=1)

time.sleep(2)

print("Arduino Connected!")

# Test Biodegradable Servo
print("Testing Biodegradable Servo...")
arduino.write(b'B')
time.sleep(3)

# Test Non-Biodegradable Servo
print("Testing Non-Biodegradable Servo...")
arduino.write(b'N')
time.sleep(3)

arduino.close()

print("Servo Test Completed!")
