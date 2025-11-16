import cv2

image = cv2.imread("photo1.jpg")
image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
image = cv2.resize(image, (700, 850))


_, result = cv2.threshold(image, 100, 255, cv2.THRESH_BINARY)
ad_result = cv2.adaptiveThreshold(image, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
                                  cv2.THRESH_BINARY, 41, 4)

cv2.imshow("Original", image)
cv2.imshow("Results", result)
cv2.imshow("Adaptive Results", ad_result)


cv2.waitKey(0)
cv2.destroyAllWindows()