import pathlib
import cv2

cascade_path = pathlib.Path(cv2.__file__).parent.absolute() / "data/haarcascade_frontalface_default.xml"

clf = cv2.CascadeClassifier(str(cascade_path))
camera = cv2.VideoCapture(0)
# image = cv2.imread("people.jpg")

while True:   #for video
    _, frame = camera.read()
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = clf.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=2,
        minSize=(30, 30),
        # maxSize= (30, 30)              #used for detecting specific sized object using dimensions (x, y)
    )


    for (x, y, width, height) in faces:
        cv2.rectangle(frame, (x, y), (x+width, y+height), (255, 0, 0), 2)


    cv2.imshow("Faces", frame)
    if cv2.waitKey(1) == ord('q'):
        break



# gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
# faces = clf.detectMultiScale(
#         gray,
#         scaleFactor=1.1,
#         minNeighbors=2,
#         minSize=(30, 30),
#     )

# for (x, y, width, height) in faces:
#         cv2.rectangle(image, (x, y), (x+width, y+height), (255, 0, 0), 2)

# cv2.imshow("Faces", image)

# cv2.waitKey(0)
camera.release()
cv2.destroyAllWindows()