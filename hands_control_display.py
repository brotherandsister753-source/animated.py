import cv2
import mediapipe as mp
import pyautogui
import math
import time


mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1)
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)
screen_width, screen_height = pyautogui.size()
prev_time = 0
sensitivity = 2

dragging = False  


while True:
    success, img = cap.read()
    if not success:
        continue

    img = cv2.flip(img, 1) 
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(img_rgb)

    if results.multi_hand_landmarks:
        handLms = results.multi_hand_landmarks[0]
        mp_draw.draw_landmarks(img, handLms, mp_hands.HAND_CONNECTIONS)

       
        x_index = handLms.landmark[8].x
        y_index = handLms.landmark[8].y
        x_thumb = handLms.landmark[4].x
        y_thumb = handLms.landmark[4].y
        x_middle = handLms.landmark[12].x
        y_middle = handLms.landmark[12].y

       
        screen_x = int(x_index * screen_width)
        screen_y = int(y_index * screen_height)

       
        cur_x, cur_y = pyautogui.position()
        move_x = cur_x + (screen_x - cur_x) / sensitivity
        move_y = cur_y + (screen_y - cur_y) / sensitivity
        pyautogui.moveTo(move_x, move_y)

       
        pinch_distance = math.hypot(x_index - x_thumb, y_index - y_thumb)
        
        if pinch_distance < 0.03:
            if not dragging:
                pyautogui.mouseDown()
                dragging = True
            cv2.circle(img, (int(x_index * img.shape[1]), int(y_index * img.shape[0])), 15, (0,0,255), cv2.FILLED)
        else:
            if dragging:
                pyautogui.mouseUp()
                dragging = False

        
        fingers_up = [
            handLms.landmark[8].y < handLms.landmark[6].y,   
            handLms.landmark[12].y < handLms.landmark[10].y, 
            handLms.landmark[16].y < handLms.landmark[14].y, 
            handLms.landmark[20].y < handLms.landmark[18].y  
        ]
        
        if fingers_up[0] and fingers_up[1] and not fingers_up[2] and not fingers_up[3]:
            pyautogui.hotkey('ctrl', 'c')
            cv2.putText(img, "CTRL+C", (20,100), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)
        
        if fingers_up[0] and fingers_up[1] and fingers_up[2] and not fingers_up[3]:
            pyautogui.hotkey('ctrl', 'v')
            cv2.putText(img, "CTRL+V", (20,140), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

    
    curr_time = time.time()
    fps = 1 / (curr_time - prev_time) if prev_time != 0 else 0
    prev_time = curr_time
    cv2.putText(img, f'FPS: {int(fps)}', (20,50), cv2.FONT_HERSHEY_SIMPLEX, 1, (255,0,0), 2)

    cv2.imshow("Advanced Hand Control", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
