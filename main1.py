import cv2
import mediapipe as mp      
import time

# Try connecting to Arduino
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
    finger_tips = [4, 8, 12, 16, 20]
    finger_pips = [3, 6, 10, 14, 18]
    fingers = []

    # Thumb (based on X instead of Y)
    if lm_list[finger_tips[0]][0] > lm_list[finger_pips[0]][0]:
        fingers.append(1)
    else:
        fingers.append(0)

    # Other fingers
    for i in range(1, 5):
        if lm_list[finger_tips[i]][1] < lm_list[finger_pips[i]][1]:
            fingers.append(1)
        else:
            fingers.append(0)

    return fingers

prev_state = "00000"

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
                current_state = ''.join(str(f) for f in fingers)
                print("Fingers:", current_state)

                if current_state != prev_state:
                    if arduino_connected:
                        arduino.write(current_state.encode())
                    prev_state = current_state

            mp_draw.draw_landmarks(img, hand_landmarks, mp_hands.HAND_CONNECTIONS)

    cv2.imshow("Gesture Detection", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
if arduino_connected:
    arduino.close()
