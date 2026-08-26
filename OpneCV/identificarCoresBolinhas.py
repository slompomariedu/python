import cv2
import numpy as np

bolinhas = cv2.imread("cores.jpg")
bolinhas = hsv = cv2.cvtColor (bolinhas, cv2.COLOR_BGR2HSV)

azul = np.array([[80,80,50],[125,255,255]])
verde = np.array([[40,100,50],[70,255,255]])
amarelo = np.array([[20,100,50],[35,255,255]])
vermelho = np.array ([[0,100,50],[15,255,255]])

