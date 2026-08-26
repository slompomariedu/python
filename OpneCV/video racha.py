import cv2
 
cap = cv2.VideoCapture('video_car.mp4')

# while(True):
# 	ret, frame = cap.read()
# 	if ret == False:
# 		break
# 	cv2.imshow('Corrida', frame)
# 	if cv2.waitKey(1) == ord('q'):
# 		break
 
# cap.release()
# cv2.destroyAllWindows()


 
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
output = cv2.VideoWriter('novo_video.mp4', fourcc, 20.0, (640,480))
 
while(cap.isOpened()):
	ret, frame = cap.read()
	if ret == True:
		frame = cv2.flip(frame, 0)
		output.write(frame)
 
		cv2.imshow('frame', frame)
		if cv2.waitKey(1) & 0xFF == ord('q'):
			break
	else:
		break
 
cap.release()
output.release()
cv2.destroyAllWindows()