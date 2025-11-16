import cv2
import numpy as np

# A global list to store the clicked point
clicked_points = []

# Mouse callback function to get HSV values
def get_hsv_values(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        # Get the HSV value of the clicked pixel
        hsv_pixel = hsv[y, x]
        print(f"Clicked HSV value: {hsv_pixel}")
        # Append the point to a list for future use if needed
        clicked_points.append(hsv_pixel)

# Open the webcam
cap = cv2.VideoCapture(0)

# Create a window and set a mouse callback
cv2.namedWindow('HSV Frame')
cv2.setMouseCallback('HSV Frame', get_hsv_values)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Convert BGR to HSV
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    
    # Display the HSV frame for clicking
    cv2.imshow('HSV Frame', hsv)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()