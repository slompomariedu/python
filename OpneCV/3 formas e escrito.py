import cv2
import numpy as np
 
# Criando uma imagem preta de tamanho 512x512
img = np.zeros((512, 512, 3), np.uint8)

cv2.rectangle(img, (200,200), (300,300), (0,0,255), -1)

cv2.circle(img, (75,75), 50, (0,255,0), -1)

img3 = cv2.ellipse(img, (430,430), (60,20), 0, 0, 360, 360, -1)

cv2.imshow('tic-tac-toe', img)
saida = cv2.waitKey(0) & 0xFF
cv2.destroyAllWindows()

k = str(saida)

img4 = np.zeros((500,500,3), np.uint8)
font = cv2.FONT_HERSHEY_SIMPLEX
cv2.putText(img4, k, (50,500), font, 1.5, (191,0,191), 4, cv2.LINE_AA)
# Mostra a segunda imagem
cv2.imshow('imagem2', img4)
cv2.waitKey(1000)
cv2.destroyAllWindows()