import cv2
import os

image = "photo.jpg"
new_width = 200
new_height = 150

script_dir = os.path.dirname(__file__)
path = os.path.join(script_dir, image)

if not os.path.exists(path):
    print("error showing {image}")
    print("try a correct image path")
    exit()

img = cv2.imread(path)

if img is None:
    print("try a correct path")
    exit()

#original dimensions
original_height, original_width = img.shape[:2]
print(f"width is {original_width}, height is {original_height}")

#resized dimensions
resize = cv2.resize(img, (new_height, new_width), interpolation=cv2.INTER_AREA)

#grao=yscale
gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

cv2.imshow("original img", img)
cv2.imshow("resized img", resize)
cv2.imshow("grayscale img", gray_img)


cv2.waitKey(0)

