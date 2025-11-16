import cv2
import numpy as np
import matplotlib.pyplot as plt

# Load grayscale image
img = cv2.imread('download.png', cv2.IMREAD_GRAYSCALE)

# Compute gradients
I_x = cv2.Sobel(img, cv2.CV_64F, 1, 0, ksize=3)
I_y = cv2.Sobel(img, cv2.CV_64F, 0, 1, ksize=3)

# Compute products of derivatives
A = cv2.GaussianBlur(I_x**2, (3,3), 1)
B = cv2.GaussianBlur(I_y**2, (3,3), 1)
C = cv2.GaussianBlur(I_x*I_y, (3,3), 1)

# Initialize output and threshold
corners = []
T = 1e4  # Lower threshold for better detection

# Corner detection loop
for y in range(img.shape[0]):
    for x in range(img.shape[1]):
        M = np.array([[A[y,x], C[y,x]], [C[y,x], B[y,x]]])
        eigvals = np.linalg.eigvals(M)
        if min(eigvals) > T:
            corners.append((x, y))

# Convert to color image for visible marking
color_img = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)

# Draw corners
for (x, y) in corners:
    cv2.circle(color_img, (x, y), 2, (0, 0, 255), -1)  # red circles

# Display result
plt.figure(figsize=(8, 6))
plt.imshow(cv2.cvtColor(color_img, cv2.COLOR_BGR2RGB))
plt.title('Detected Corners using Harris (λ_small > T)')
plt.axis('off')
plt.show()
