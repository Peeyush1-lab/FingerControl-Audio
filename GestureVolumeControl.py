import cv2
import math
import time
import numpy as np
from ctypes import cast, POINTER
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
import Module.HandDetectionModule as htm

cap = cv2.VideoCapture(0)
cap.set(3, 640)
cap.set(4, 480)

hands = htm.HandDetection(maxHands=4, Detectconf=0.8, TrackConf=0.8)

devices = AudioUtilities.GetSpeakers()
volume = devices.EndpointVolume
min_vol, max_vol, _ = volume.GetVolumeRange()

vol = 0
vol_bar = 350
vol_per = 0
smoothness = 5
p_time = 0

while True:
    success, frame = cap.read()
    if not success:
        break

    frame = hands.FindHands(frame)
    lm_list = hands.FindPosition(frame)

    if lm_list:
        x1, y1 = lm_list[4][1], lm_list[4][2]
        x2, y2 = lm_list[8][1], lm_list[8][2]
        cx, cy = (x1 + x2) // 2, (y1 + y2) // 2

        cv2.circle(frame, (x1, y1), 15, (255, 0, 255), -1)
        cv2.circle(frame, (x2, y2), 15, (255, 0, 255), -1)
        cv2.circle(frame, (cx, cy), 15, (255, 0, 255), -1)
        cv2.line(frame, (x1, y1), (x2, y2), (255, 0, 255), 3)

        length = math.hypot(x2 - x1, y2 - y1)

        vol = np.interp(length, [30, 300], [min_vol, max_vol])
        vol_bar = np.interp(length, [30, 300], [350, 110])
        vol_per = np.interp(length, [30, 300], [0, 100])

        vol = smoothness * round(vol / smoothness)
        volume.SetMasterVolumeLevel(vol, None)

        if length < 25:
            cv2.circle(frame, (cx, cy), 15, (0, 255, 0), -1)

    cv2.rectangle(frame, (50, 110), (80, 350), (255, 0, 0), 2)
    cv2.rectangle(frame, (50, int(vol_bar)), (80, 350), (255, 0, 0), -1)
    cv2.putText(frame, f'{int(vol_per)} %', (45, 390),
                cv2.FONT_HERSHEY_COMPLEX, 1, (255, 0, 0), 3)

    c_time = time.time()
    fps = 1 / (c_time - p_time)
    p_time = c_time
    cv2.putText(frame, f'FPS: {int(fps)}', (500, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    cv2.imshow("Gesture Volume Control", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()