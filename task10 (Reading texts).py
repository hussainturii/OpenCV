import cv2

img = cv2.imread('photo1.jpg')
img = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
# img = cv2.GaussianBlur(img, (5, 5), 0) # sometimes blurring the image helps (said gpt)

_, results = cv2.threshold(img, 100, 255, cv2.THRESH_BINARY) # elements intensity above 100 -> 255 (made white) 
                                                            # and all others are -> 0 (black)
adaptive = cv2.adaptiveThreshold(img, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 201, 4) # applies an adaptive threshold. This method calculates 
# a unique threshold for small regions of the image, making it suitable for images with uneven lighting. must be an odd number (201) and (4) is the number that is subracted from the sum to adjust lighting/noise

ret, otsu_result = cv2.threshold(img, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU) # otsu automatically finds the best threshold

cv2.imshow("Image", img)
cv2.imshow("Otsu Image", otsu_result)
cv2.imshow("Threshed", results)
cv2.imshow("Adaptive Threshed", adaptive)


cv2.waitKey(0)
cv2.destroyAllWindows()

