import cv2
import numpy as np

dog = cv2.imread('dog.jpg', cv2.IMREAD_COLOR)
dogCinza = cv2.imread('dog.jpg', cv2.IMREAD_GRAYSCALE)
dogTransp = cv2.imread('dog.jpg', cv2.IMREAD_UNCHANGED)

cv2.imshow('dog', dog)
x = cv2.waitKey(0)
print('TECLA APRTADA:', x)
cv2.destroyAllWindows()


cv2.imshow('dogao', dog)
cv2.imshow('dogao2', dogCinza)
cv2.imshow('dogao3', dogTransp)
cv2.waitKey(0)