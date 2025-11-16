import cv2
import numpy as np

# (Keep your order_points and four_point_transform functions as they are)
def order_points(pts):
    """
    Orders the four points of a quadrilateral.
    """
    rect = np.zeros((4, 2), dtype="float32")
    
    s = pts.sum(axis=1)
    rect[0] = pts[np.argmin(s)]
    rect[2] = pts[np.argmax(s)]
    
    diff = np.diff(pts, axis=1)
    rect[1] = pts[np.argmin(diff)]
    rect[3] = pts[np.argmax(diff)]
    
    return rect

def four_point_transform(image, pts):
    """
    Applies a perspective transform.
    """
    rect = order_points(pts)
    (tl, tr, br, bl) = rect
    
    widthA = np.sqrt(((br[0] - bl[0]) ** 2) + ((br[1] - bl[1]) ** 2))
    widthB = np.sqrt(((tr[0] - tl[0]) ** 2) + ((tr[1] - tl[1]) ** 2))
    maxWidth = max(int(widthA), int(widthB))
    
    heightA = np.sqrt(((tr[0] - br[0]) ** 2) + ((tr[1] - br[1]) ** 2))
    heightB = np.sqrt(((tl[0] - bl[0]) ** 2) + ((tl[1] - bl[1]) ** 2))
    maxHeight = max(int(heightA), int(heightB))
    
    dst = np.array([
        [0, 0],
        [maxWidth - 1, 0],
        [maxWidth - 1, maxHeight - 1],
        [0, maxHeight - 1]], dtype="float32")
    
    M = cv2.getPerspectiveTransform(rect, dst)
    warped = cv2.warpPerspective(image, M, (maxWidth, maxHeight))
    
    return warped

# 1. Load the image and resize for easier processing
image = cv2.imread('document.jpg')
if image is None:
    print("Error: Could not load the image. Make sure 'document.jpg' exists.")
    exit()

ratio = image.shape[0] / 500.0
orig_image = image.copy()
image = cv2.resize(image, (int(image.shape[1] / ratio), 500))

# 2. Preprocessing
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
blurred = cv2.GaussianBlur(gray, (5, 5), 0)
edged = cv2.Canny(blurred, 75, 200)

# Display intermediate results
cv2.imshow("Original", image)
cv2.imshow("Grayscale", gray)
cv2.imshow("Blurred", blurred)
cv2.imshow("Edged", edged)
cv2.waitKey(0)

# 3. Find the Document
contours, hierarchy = cv2.findContours(edged.copy(), cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
contours = sorted(contours, key=cv2.contourArea, reverse=True)[:5]
screenCnt = None

for c in contours:
    perimeter = cv2.arcLength(c, True)
    approx = cv2.approxPolyDP(c, 0.02 * perimeter, True)
    if len(approx) == 4:
        screenCnt = approx
        break

if screenCnt is not None:
    print("Document corners detected!")
    cv2.drawContours(image, [screenCnt], -1, (0, 255, 0), 2)
    cv2.imshow("Outline", image)
    cv2.waitKey(0)
    
    # 4. Apply the Perspective Transform
    # **This is where the new, top-down image is created.**
    warped = four_point_transform(orig_image, screenCnt.reshape(4, 2) * ratio)
    
    # **Add this line to display the 'warped' image.**
    cv2.imshow("Warped View", warped)
    cv2.waitKey(0)
    
    # 5. Final Cleanup
    warped_gray = cv2.cvtColor(warped, cv2.COLOR_BGR2GRAY)
    final_scan = cv2.adaptiveThreshold(warped_gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11, 2)
    
    cv2.imshow("Final Scanned Document", final_scan)
    cv2.waitKey(0)

cv2.destroyAllWindows()