import cv2
import mediapipe as mp
import time

# Try to connect to Arduino
try:
    import serial
    arduino = serial.Serial('COM3', 9600)
    time.sleep(2)
    arduino_connected = True
    print("✅ Arduino connected.")
except:
    arduino_connected = False
    print("⚠️ Arduino not connected. Running in demo mode.")

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1)
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

def get_finger_states(lm_list):
    finger_tips = [8, 12, 16, 20]
    fingers = []

    # Thumb
    if lm_list[4][0] < lm_list[3][0]:
        fingers.append(1)
    else:
        fingers.append(0)

    # Other fingers
    for tip in finger_tips:
        if lm_list[tip][1] < lm_list[tip - 2][1]:
            fingers.append(1)
        else:
            fingers.append(0)

    return fingers

prev_gesture = ""

while True:
    success, img = cap.read()
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    result = hands.process(img_rgb)

    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            lm_list = []
            for id, lm in enumerate(hand_landmarks.landmark):
                h, w, _ = img.shape
                lm_list.append((int(lm.x * w), int(lm.y * h)))

            if lm_list:
                fingers = get_finger_states(lm_list)
                print("Fingers:", fingers)

                # Only two gestures: Open (all 1s) or Fist (all 0s)
                if fingers == [1, 1, 1, 1, 1] and prev_gesture != "open":
                    print("Gesture: OPEN")
                    if arduino_connected:
                        arduino.write(b'O')
                    prev_gesture = "open"

                elif fingers == [0, 0, 0, 0, 0] and prev_gesture != "close":
                    print("Gesture: CLOSE")
                    if arduino_connected:
                        arduino.write(b'C')
                    prev_gesture = "close"

            mp_draw.draw_landmarks(img, hand_landmarks, mp_hands.HAND_CONNECTIONS)

    cv2.imshow("Gesture Detection", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
if arduino_connected:
    arduino.close()
