import cv2
import random
import numpy as np

fourcc = cv2.VideoWriter_fourcc (*"mp4v")
output = cv2.VideoWriter ("frames.mp4", fourcc, 30.0, (500,500))

for i in range(20):
    frame = np.full((500, 500, 3), (180, 130, 70), np.uint8)
    cv2.circle(frame, (random.randint(0, 500), random.randint(0, 500)), 45, (0, 0, 0), -1)
    for j in range(15):
        output.write(frame)

output.release()
