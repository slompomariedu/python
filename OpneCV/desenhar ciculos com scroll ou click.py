import cv2
import numpy as np
import random

img = np.zeros((512, 512, 3), np.uint8)

def funcao(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        cv2.ellipse(img, (x,y), (60,20), 0, 0, 360, 360, -1)
    elif event == cv2.EVENT_MOUSEWHEEL:
        cv2.circle(img, (x,y), 50, (0,255,0), -1)

cv2.namedWindow('janela')
cv2.setMouseCallback('janela', funcao)

while(True):

	cv2.imshow('janela', img)
	if cv2.waitKey(10) & 0xFF == 27:
		break
cv2.destroyAllWindows()