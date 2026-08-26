import cv2 

cap = cv2.VideoCapture(0)
i = 1

while True:
    
    if cv2.waitKey(10) & 0xFF == ord("0"):
        cv2.imwrite(f"foto {i}.jpg", frame)
        i += 1
        
      
    ret, frame = cap.read()
    if ret == False:
        break
    
    cv2.imshow("Camera", frame)
    if cv2.waitKey(1) == ord ("q"):
        break
    
cap.release()
cv2.destroyAllWindows()