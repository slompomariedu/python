import cv2

cap = cv2.VideoCapture(0)
cont = 0
while True:

    ret, frame = cap.read()

    cv2.imshow("Camera", frame)

    tecla = cv2.waitKey(1)

    if tecla == ord(" "):
        cv2.imwrite(f"foto{cont}.jpg", frame)
        print("Foto salva!")
        cont+=1

    if tecla == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()