#task3(imageRotation)
import cv2
import numpy as np
import os


script_dir = os.path.dirname(os.path.abspath(__file__))
main_img_path = os.path.join(script_dir, "sunset.jpg")

# Load an image (e.g., a picture of a document taken at an angle)
img = cv2.imread(main_img_path)

if img is None:
    print("Error: Could not load image.")
    exit()

# Define the points of the original image (e.g., corners of the document)
# These are the four corners of the object in the image, in order (top-left, top-right, bottom-right, bottom-left)
pts1 = np.float32([[100, 450], [700, 450], [700, 460], [100, 460]]) # Example points

# Define the desired output image points (e.g., a rectangular view from above)
# These should form a rectangle of desired width and height
width_out = 500
height_out = 600
pts2 = np.float32([[350, 200], [550, 200], [550, 350], [350, 350]]) # Example output points

# Get the perspective transformation matrix
matrix = cv2.getPerspectiveTransform(pts1, pts2)

# Apply the perspective transformation
# The third argument is the size of the output image (width, height)
result = cv2.warpPerspective(img, matrix, (width_out, height_out))

cv2.imshow('Original Image', img)
cv2.imshow('Warped Perspective', result)
cv2.waitKey(0)
cv2.destroyAllWindows()