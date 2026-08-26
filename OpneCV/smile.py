import cv2
import numpy as np

img = np.zeros((500, 500, 3), np.uint8)
cv2.circle(img, (250, 250), 225, (0, 255, 255), -1)

def funcao(event, x, y, flag, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        cv2.ellipse(img, (x, y), (50, 90),  0, 0, 360, (255, 255, 255), -1)
    elif event == cv2.EVENT_RBUTTONDOWN:
        cv2.ellipse(img, (x, y), (100, 70),  0, 180, 0, (0, 0, 139), -1)
    elif event == cv2.EVENT_MOUSEWHEEL:
        cv2.circle(img, (x, y), 30, (230, 224, 176), -1)

cv2.namedWindow("janela")
cv2.setMouseCallback("janela", funcao)

while True:
    cv2.imshow("janela", img)
    if cv2.waitKey(10) & 0xFF == 27:
            break

cv2.imwrite("carinha_feliz.jpg", img)

cv2.destroyAllWindows()