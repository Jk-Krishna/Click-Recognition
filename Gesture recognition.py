#%%
!pip install opencv-python
!pip install mediapipe
!pip install pyautogui
!pip install numpy
#%%
import cv2

cap = cv2.VideoCapture(0)

while True:
    success, img = cap.read()
    cv2.imshow("Webcam Test", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
#%%
import cv2
import mediapipe as mp
import pyautogui

screen_w, screen_h = pyautogui.size()

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1)
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

while True:
    success, img = cap.read()
    img = cv2.flip(img, 1)
    h, w, c = img.shape

    rgb_img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_img)

    if results.multi_hand_landmarks:
        for hand in results.multi_hand_landmarks:
            index_finger = hand.landmark[8]
            thumb = hand.landmark[4]

            # Screen move
            screen_x = int(index_finger.x * screen_w)
            screen_y = int(index_finger.y * screen_h)
            pyautogui.moveTo(screen_x, screen_y)

            # Distance between thumb & index finger
            dist = abs(index_finger.x - thumb.x) + abs(index_finger.y - thumb.y)

            # If fingers close → click
            if dist < 0.03:
                pyautogui.click()
                pyautogui.sleep(0.2)  # to avoid double click spam

    mp_draw.draw_landmarks(img, hand, mp_hands.HAND_CONNECTIONS)


    cv2.imshow("Hand Mouse Control", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
#%%
import cv2
import mediapipe as mp
import pyautogui

# Screen size
screen_w, screen_h = pyautogui.size()

# Mediapipe hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1)
mp_draw = mp.solutions.drawing_utils

# Camera
cap = cv2.VideoCapture(0)

# Smoothening variables
prev_x, prev_y = 0, 0
smoothening = 7

while True:
    success, img = cap.read()
    img = cv2.flip(img, 1)  # Mirror
    h, w, c = img.shape

    rgb_img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_img)

    if results.multi_hand_landmarks:
        for hand in results.multi_hand_landmarks:
            # Index finger for cursor
            index_finger = hand.landmark[8]
            screen_x = int(index_finger.x * screen_w)
            screen_y = int(index_finger.y * screen_h)

            # Smooth cursor
            curr_x = prev_x + (screen_x - prev_x) / smoothening
            curr_y = prev_y + (screen_y - prev_y) / smoothening
            pyautogui.moveTo(curr_x, curr_y)
            prev_x, prev_y = curr_x, curr_y

            # Middle finger click
            middle_tip = hand.landmark[12]
            middle_base = hand.landmark[9]
            if middle_tip.y < middle_base.y:
                pyautogui.click()
                pyautogui.sleep(0.2)  # avoid click spam

            # Draw hand landmarks
            mp_draw.draw_landmarks(img, hand, mp_hands.HAND_CONNECTIONS)

    cv2.imshow("Hand Mouse Control", img)

    # Quit with 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
#%%
import cv2
import mediapipe as mp
import pyautogui
import time

# Screen size
screen_w, screen_h = pyautogui.size()

# Mediapipe hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7, min_tracking_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

# Camera
cap = cv2.VideoCapture(0)

# Smoothening variables
prev_x, prev_y = 0, 0
smoothening = 5  # smaller = more responsive, bigger = smoother

# Frame rate control
prev_time = 0
fps_limit = 60  # limit FPS for smoother motion

while True:
    success, img = cap.read()
    img = cv2.flip(img, 1)  # Mirror
    h, w, c = img.shape

    rgb_img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_img)

    if results.multi_hand_landmarks:
        for hand in results.multi_hand_landmarks:
            # Index finger for cursor
            index_finger = hand.landmark[8]
            screen_x = int(index_finger.x * screen_w)
            screen_y = int(index_finger.y * screen_h)

            # Smooth cursor
            curr_x = prev_x + (screen_x - prev_x) / smoothening
            curr_y = prev_y + (screen_y - prev_y) / smoothening
            pyautogui.moveTo(curr_x, curr_y)
            prev_x, prev_y = curr_x, curr_y

            # Middle finger click
            middle_tip = hand.landmark[12]
            middle_base = hand.landmark[9]
            if middle_tip.y < middle_base.y:
                pyautogui.click()
                pyautogui.sleep(0.1)  # avoid click spam

            # Draw hand landmarks
            mp_draw.draw_landmarks(img, hand, mp_hands.HAND_CONNECTIONS)

    # Show camera
    cv2.imshow("Hand Mouse Control", img)

    # Limit FPS
    current_time = time.time()
    if (current_time - prev_time) < 1/fps_limit:
        time.sleep(1/fps_limit - (current_time - prev_time))
    prev_time = current_time

    # Quit with 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

#%%
import cv2
import mediapipe as mp
import pyautogui
import time
import math

# Screen size
screen_w, screen_h = pyautogui.size()

# Mediapipe hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7, min_tracking_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

# Camera
cap = cv2.VideoCapture(0)

# Smoothening variables
prev_x, prev_y = 0, 0
smoothening = 1  # smaller → more responsive, smoother

# FPS control
prev_time = 0
fps_limit = 2400 # higher FPS → smoother cursor

while True:
    success, img = cap.read()
    img = cv2.flip(img, 1)
    h, w, c = img.shape

    rgb_img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_img)

    if results.multi_hand_landmarks:
        for hand in results.multi_hand_landmarks:
            # Cursor control using index finger
            index_finger = hand.landmark[8]
            screen_x = int(index_finger.x * screen_w)
            screen_y = int(index_finger.y * screen_h)

            # Smooth cursor
            curr_x = prev_x + (screen_x - prev_x) / smoothening
            curr_y = prev_y + (screen_y - prev_y) / smoothening
            pyautogui.moveTo(curr_x, curr_y)
            prev_x, prev_y = curr_x, curr_y

            # Simplified click: Index + Middle finger pinch
            index_tip = hand.landmark[8]
            middle_tip = hand.landmark[12]
            distance = math.hypot(index_tip.x - middle_tip.x, index_tip.y - middle_tip.y)
            if distance < 0.05:  # adjust threshold for easy click
                pyautogui.click()
                pyautogui.sleep(0.1)  # avoid spam clicks

            # Draw landmarks
            mp_draw.draw_landmarks(img, hand, mp_hands.HAND_CONNECTIONS)

    # Show camera
    cv2.imshow("Hand Mouse Control", img)

    # FPS control
    current_time = time.time()
    if (current_time - prev_time) < 1/fps_limit:
        time.sleep(1/fps_limit - (current_time - prev_time))
    prev_time = current_time

    # Quit with 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

#%%
import cv2
import mediapipe as mp
import pyautogui
import time

# Screen size
screen_w, screen_h = pyautogui.size()

# Mediapipe hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7, min_tracking_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

# Camera
cap = cv2.VideoCapture(0)

# Smoothening variables
prev_x, prev_y = 0, 0
smoothening = 4  # smaller → more responsive, smoother

# FPS control
prev_time = 0
fps_limit = 120

# For index finger tap click
prev_index_y = 0

while True:
    success, img = cap.read()
    img = cv2.flip(img, 1)
    h, w, c = img.shape

    rgb_img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_img)

    if results.multi_hand_landmarks:
        for hand in results.multi_hand_landmarks:
            # Cursor control using index finger
            index_finger = hand.landmark[8]
            screen_x = int(index_finger.x * screen_w)
            screen_y = int(index_finger.y * screen_h)

            # Smooth cursor
            curr_x = prev_x + (screen_x - prev_x) / smoothening
            curr_y = prev_y + (screen_y - prev_y) / smoothening
            pyautogui.moveTo(curr_x, curr_y)
            prev_x, prev_y = curr_x, curr_y

            # Click detection: Index finger tap down
            if (index_finger.y - prev_index_y) > 0.03:  # sudden downward movement
                pyautogui.click()
                pyautogui.sleep(0.15)  # avoid spam clicks
            prev_index_y = index_finger.y

            # Draw hand landmarks
            mp_draw.draw_landmarks(img, hand, mp_hands.HAND_CONNECTIONS)

    # Show camera
    cv2.imshow("Hand Mouse Control", img)

    # FPS control
    current_time = time.time()
    if (current_time - prev_time) < 1/fps_limit:
        time.sleep(1/fps_limit - (current_time - prev_time))
    prev_time = current_time

    # Quit with 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

#%%
import cv2
import mediapipe as mp
import pyautogui
import time
import math

# Screen size
screen_w, screen_h = pyautogui.size()

# Mediapipe hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7, min_tracking_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

# Camera
cap = cv2.VideoCapture(0)

# Smoothening variables
prev_x, prev_y = 0, 0
smoothening = 1  # smaller → more responsive, smoother

# FPS control
prev_time = 0
fps_limit = 2400

# Click control
clicked = False
pinch_threshold = 0.05  # distance threshold

while True:
    success, img = cap.read()
    img = cv2.flip(img, 1)
    h, w, c = img.shape

    rgb_img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_img)

    if results.multi_hand_landmarks:
        for hand in results.multi_hand_landmarks:
            # Cursor control using index finger
            index_finger = hand.landmark[8]
            screen_x = int(index_finger.x * screen_w)
            screen_y = int(index_finger.y * screen_h)

            # Smooth cursor
            curr_x = prev_x + (screen_x - prev_x) / smoothening
            curr_y = prev_y + (screen_y - prev_y) / smoothening
            pyautogui.moveTo(curr_x, curr_y)
            prev_x, prev_y = curr_x, curr_y

            # Pinch detection for click
            thumb_tip = hand.landmark[4]
            distance = math.hypot(index_finger.x - thumb_tip.x, index_finger.y - thumb_tip.y)

            if distance < pinch_threshold and not clicked:
                pyautogui.click()
                clicked = True
                pyautogui.sleep(0.1)
            elif distance >= pinch_threshold:
                clicked = False  # reset click when fingers separate

            # Draw landmarks
            mp_draw.draw_landmarks(img, hand, mp_hands.HAND_CONNECTIONS)

    # Show camera
    cv2.imshow("Hand Mouse Control", img)

    # FPS control
    current_time = time.time()
    if (current_time - prev_time) < 1/fps_limit:
        time.sleep(1/fps_limit - (current_time - prev_time))
    prev_time = current_time

    # Quit with 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

#%%
-