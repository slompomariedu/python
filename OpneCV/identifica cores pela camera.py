import cv2 
import numpy as np

cap = cv2.VideoCapture(0)


azul = np.array([[80, 80, 50], [125, 255, 255]])
verde = np.array([[40, 80, 50], [78, 255, 255]])
amarelo = np.array([[20, 80, 50], [32, 255, 255]])
vermelho = np.array([[0, 80, 50], [12, 255, 255]])

while True:
     
    ret, frame = cap.read()
    if ret == False:
        break
    
    cv2.imshow("Camera", frame)
    if cv2.waitKey(1) == ord ("q"):
        break
    
    coress = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    
    img_azul = cv2.inRange(coress, azul[0], azul[1])
    img_verde = cv2.inRange(coress, verde[0], verde[1])
    img_amarelo = cv2.inRange(coress, amarelo[0], amarelo[1])
    img_vermelho = cv2.inRange(coress, vermelho[0], vermelho[1])
    
    
    
    
    
    
    
    
cap.release()
cv2.destroyAllWindows()