import cv2

video = cv2.VideoCapture("people.mp4")
# cv2.VideoCapture(0) # when using camera
subtractor = cv2.createBackgroundSubtractorMOG2(10, 50)
# Both parameters in `cv2.createBackgroundSubtractorMOG2()` control how the algorithm adapts to a scene 
# and how sensitive it is to motion. **`history`** is the number of past frames used to build a robust background model; 
# a higher value makes the model less reactive to long-term changes. **`varThreshold`** is the sensitivity threshold for detecting motion; 
# a lower value means the algorithm will detect even small movements and noise.

while True:
    ret, frame = video.read()
    if ret:
        mask = subtractor.apply(frame)
        cv2.imshow("Mask", mask)
        if cv2.waitKey(5) == ord('q'):
            break

    else:
        video = cv2.imshow('people.mp4')

cv2.destroyAllWindows()
video.release()
