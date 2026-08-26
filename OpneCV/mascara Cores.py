import cv2
import numpy as np

imagem = cv2.imread("melao.jpg")

hsv = cv2.cvtColor (imagem, cv2.COLOR_BGR2HSV)

baixo = np.array([40,100,50])
alto = np.array([80,255,255])

mascara = cv2.inRange(hsv, baixo,alto)

cv2.imshow("Original", imagem)
cv2.imshow("Mascara verde", mascara)

cv2.waitKey(0)
cv2.destroyAllWindows()