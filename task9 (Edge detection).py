import cv2
import numpy as np

camera = cv2.VideoCapture(0)


while True:
    _, frame = camera.read()
    cv2.imshow('Camera', frame)

    laplacian = cv2.Laplacian(frame, cv2.CV_64F)
    laplacian = np.uint8(laplacian) # using this function makes all negavtive values -> 0, hence output is grainy/poor sometimes
    cv2.imshow('laplacian', laplacian)

    edges = cv2.Canny(frame, 150, 125) # increasing the threshold decreases the noise but to a certain point. after it, it loses the lines itself
    cv2.imshow('Canny', edges)


    if cv2.waitKey(5) == ord ('q'):
        break

camera.release()
cv2.destroyAllWindows()



# import cv2  # Import the OpenCV library for computer vision.
# import numpy as np  # Import NumPy for numerical operations, specifically for array manipulation.

# camera = cv2.VideoCapture(0)  # Initializes a connection to the default webcam (index 0).

# while True:  # Starts an infinite loop to continuously capture and process video frames.
#     _, frame = camera.read()  # Reads a single frame from the camera. The first returned value is a boolean, which we discard with `_`.
#     cv2.imshow('Camera', frame)  # Displays the original live camera feed in a window named 'Camera'.

#     # --- Laplacian Edge Detection ---
#     # The Laplacian operator finds regions of rapid intensity change (edges).
#     # It calculates the second derivative of the image.
#     laplacian = cv2.Laplacian(frame, cv2.CV_64F)  # Applies the Laplacian filter. CV_64F ensures the output can hold negative values, which are produced by the filter.
#     laplacian = np.uint8(laplacian)  # This line converts the 64-bit float output to an 8-bit unsigned integer.
#     # NOTE: This conversion is problematic because it clips all negative values to 0, causing a loss of half the edge information.
#     # As a result, the output can appear grainy or incomplete.
#     cv2.imshow('laplacian', laplacian)  # Displays the resulting Laplacian image.

#     # --- Canny Edge Detection ---
#     # The Canny edge detector is a multi-stage algorithm widely considered a standard for edge detection.
#     # It's more robust and less susceptible to noise than the Laplacian.
#     # The parameters are minVal and maxVal, which are used for hysteresis thresholding.
#     edges = cv2.Canny(frame, 150, 125)  # Applies the Canny filter. The values 150 and 125 are the max and min thresholds.
#     # Hysteresis Thresholding: An edge is considered a 'true edge' if its gradient is above the `maxVal` (150).
#     # If the gradient is between `maxVal` and `minVal` (125), it's only considered a true edge if it's connected to a 'true edge'.
#     # This process helps eliminate weak edges and noise.
#     cv2.imshow('Canny', edges)  # Displays the Canny edges in a window named 'Canny'.

#     if cv2.waitKey(5) == ord('q'):  # Waits for 5 milliseconds for a key press. If 'q' is pressed, it returns its ASCII value, and the loop breaks.
#         break

# camera.release()  # Releases the camera resource.
# cv2.destroyAllWindows()  # Closes all OpenCV windows.

# ***

# ### Canny vs. Laplacian Edge Detection 

# You're using two different methods to find edges, and it's important to understand the difference between them.

# **Laplacian** is a simple filter that's very sensitive to noise. It works by finding pixels with high intensity change (steep slopes). However, because it's so sensitive, a noisy image can result in a lot of false edges. The biggest problem in your code is that converting the output to `np.uint8` discards negative values, which represent a significant portion of the edge data, leading to a poor, incomplete result.

# **Canny** is a much more sophisticated and reliable edge detection algorithm. It involves several steps: blurring, finding image gradients, and applying **hysteresis thresholding**. This final step is what makes Canny so powerful. It uses two thresholds (`maxVal` and `minVal`) to distinguish between strong edges and weak edges, filtering out noise and keeping only the most significant edges. This is why Canny's output is generally much cleaner and more accurate than a simple Laplacian.