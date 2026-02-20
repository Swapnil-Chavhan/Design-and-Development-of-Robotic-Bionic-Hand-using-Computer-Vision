import serial
import speech_recognition as sr
import time

# Connect to Arduino (change COM port accordingly)
try:
    arduino = serial.Serial('COM4', 9600, timeout=1)  # Replace with your actual port (e.g., COM4, etc.)
    time.sleep(2)  # Wait for Arduino to reset
    print("🔌✅Connected to Arduino.")
except serial.SerialException:
    print("❌ Could not connect to Arduino. Check your COM port.")
    exit()

# Initialize the recognizer
recognizer = sr.Recognizer()

# List of allowed voice commands
valid_commands = [
    "thumb open", "thumb close",
    "index finger open", "index finger close",
    "middle finger open", "middle finger close",
    "ring finger open", "ring finger close",
    "pinky finger open", "pinky finger close",
    "all fingers open", "all fingers close"
]

print("🎤 Ready to receive voice commands. Speak clearly...")

while True:
    try:
        with sr.Microphone() as source:
            print("\n🎙️ Say a command (e.g., 'ring finger close'):")
            audio = recognizer.listen(source)

            # Convert speech to text
            command = recognizer.recognize_google(audio).lower()
            print(f"🗣️ You said: {command}")

            if command in valid_commands:
                arduino.write((command + "\n").encode())  # Send command to Arduino
                print("📤 Sent command to Arduino.")
            else:
                print("⚠️ Command not recognized. Please try again.")

    except sr.UnknownValueError:
        print("😕 Could not understand your voice. Speak clearly.")
    except sr.RequestError:
        print("🚫 Could not connect to Google Speech API.")
    except KeyboardInterrupt:
        print("👋 Exiting program...")
        break
