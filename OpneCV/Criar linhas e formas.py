import cv2
import numpy as np
 
# Criando uma imagem preta de tamanho 512x512
img = np.zeros((512, 512, 3), np.uint8)
 
# Linhas Horizontais (imagem, (xi,yi), (xf,yf), (color), (thickness))
cv2.line(img, (150,0), (150,512), (255,255,255), 5)
cv2.line(img, (350,0), (350,512), (255,255,255), 5)
 
# Linhas Verticais (imagem, (xi,yi), (xf,yf), (color), (thickness))
cv2.line(img, (0,150), (512,150), (255,255,255), 5)
cv2.line(img, (0,350), (512,350), (255,255,255), 5)
 
cv2.imshow('tic-tac-toe', img)
cv2.waitKey(0) & 0xFF
cv2.destroyAllWindows()

# Retângulo (imagem, (xi,yi), (xf,yf), (color), (thickness))
cv2.rectangle(img, (200,200), (300,300), (0,255,0), -1)
 
cv2.imshow('tic-tac-toe', img)
cv2.waitKey(0) & 0xFF
cv2.destroyAllWindows()

# Círculo (imagem, (xc,yc), (raio), (color), (thickness))
cv2.circle(img, (75,75), 50, (0,0,255), -1)
cv2.imshow("tic-tac-toe", img)
cv2.waitKey(0) & 0xFF
cv2.destroyAllWindows()

# Tipo de fonte
font = cv2.FONT_HERSHEY_SIMPLEX
 
# Texto a ser escrito
texto = "Tabuleiro maneiro"
 
# Escrevendo um texto (imagem, texto, (xi,yi), tipodefonte, tamanhodafonte, color, thickness, lineType)
cv2.putText(img, texto, (50,500), font, 1.5, (191,0,191), 4, cv2.LINE_AA)
 
cv2.imshow("tic-tac-toe", img)
cv2.waitKey(0) & 0xFF
cv2.destroyAllWindows()


