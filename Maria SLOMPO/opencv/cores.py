import cv2
import numpy as np

cores = {
    "VERMELHO": ([0, 100, 100], [10, 255, 255]),
    "AMARELO": ([20, 100, 100], [35, 255, 255]),
    "VERDE": ([40, 70, 40], [80, 255, 255]),
    "AZUL": ([90, 100, 100], [130, 255, 255])
}
cap = cv2.VideoCapture(0)

while True:

    ret, frame = cap.read()

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    for nome, (baixo, alto) in cores.items():

        baixo = np.array(baixo)
        alto = np.array(alto)

        mascara = cv2.inRange(hsv, baixo, alto)

        quantidade = cv2.countNonZero(mascara)

        if quantidade > 1000:

            cv2.putText(frame,"COR: " + nome,(30, 50),cv2.FONT_HERSHEY_SIMPLEX,1,(255, 255, 255)Z)

    cv2.imshow("Reconhecimento de Cores", frame)

    if cv2.waitKey(1) == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()