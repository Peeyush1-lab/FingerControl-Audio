import cv2
from mediapipe.python.solutions import hands,drawing_utils

class HandDetection():

    def __init__(self,maxHands=2,Detectconf=0.5,TrackConf=0.5):
        self.Palm = None
        self.my_hands = hands.Hands(max_num_hands=maxHands,min_detection_confidence=Detectconf,min_tracking_confidence=TrackConf)

    def FindHands(self,frame,draw=True):
        rgb = cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)
        self.result = self.my_hands.process(rgb)
        if self.result.multi_hand_landmarks:
            for landmarks in self.result.multi_hand_landmarks:
                if draw:
                    drawing_utils.draw_landmarks(frame,landmarks,hands.HAND_CONNECTIONS)
        return frame

    def FindPosition(self,frame,Handno=0,draw=False):
        lmlist = []
        if self.result.multi_hand_landmarks:
            if self.result.multi_handedness:
                self.Palm = self.result.multi_handedness[Handno].classification[0].label
            lmhands = self.result.multi_hand_landmarks[Handno]
            for id,lms in enumerate(lmhands.landmark):
                h,w = frame.shape[:2]
                px,py,pz = int(w*lms.x),int(h*lms.y),w*lms.z
                pz = round(pz,2)
                lmlist.append([id,px,py,pz])
                if draw:
                    cv2.circle(frame,(px,py),7,(0,255,0),-1)
        return lmlist


def main():

    my_hands = HandDetection(5,0.6,0.6)
    cap = cv2.VideoCapture(0)

    while True:

        success,frame = cap.read()
        frame = cv2.flip(frame,1)
        my_hands.FindHands(frame)

        if not success:
            break
        lm = my_hands.FindPosition(frame,draw=True)
        cv2.imshow("Hand Recognition",frame)
        if cv2.waitKey(1) & 255 == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()