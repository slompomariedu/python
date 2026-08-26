import cv2
import numpy as np
import random

img = np.zeros((512, 512, 3), np.uint8)

def funcao(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        cv2.circle(img, (x,y), 20, (b,g,r), -1)

b = 0
g = 0
r = 0

cv2.namedWindow('janela')
cv2.setMouseCallback('janela', funcao)

# Tipo de fonte
font = cv2.FONT_HERSHEY_SIMPLEX
# Texto a ser escrito

while True:

    cv2.rectangle(img, (10,10), (230,170), (0,0,0), -1)

    # Escrevendo um texto (imagem, texto, (xi,yi), tipodefonte, tamanhodafonte, color, thickness, lineType)
    cv2.putText(img, f"Red = {r}", (20,50), font, 1, (0,0,250), 4, cv2.LINE_AA)
    cv2.putText(img, f"Green = {g}", (20,100), font, 1, (0,250,0), 4, cv2.LINE_AA)
    cv2.putText(img, f"Blue = {b}", (20,150), font, 1, (250,0,0), 4, cv2.LINE_AA)

    cv2.imshow('janela', img)

    digitado = cv2.waitKey(10)

    if digitado & 0xFF == (ord("r") | ord("R")):
        r += 10
        if r > 250:
            r = 0
    if digitado & 0xFF == (ord("g") | ord("G")):
        g += 10
        if g > 250:
            g = 0
    if digitado & 0xFF == (ord("b") | ord("B")):
        b += 10
        if b > 250:
            b = 0
    elif digitado & 0xFF == 27:
        break
    
    
cv2.destroyAllWindows()