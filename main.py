import cv2
import numpy as np
import time

vide = cv2.VideoCapture(0)
time.sleep(1)

while True:
    check,frame = vide.read()
    gray_frame = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    gframe_gaussian = cv2.GaussianBlur(gray_frame,(21,21),0)



    cv2.imshow("my video",gframe_gaussian)

    
    key = cv2.waitKey(1)

    if key == ord("q"):
        break
    print(frame)


vide.release()