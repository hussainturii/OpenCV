import cv2
import numpy as np


video_path = 'people.mp4' 
cap = cv2.VideoCapture(video_path)

fps = int(cap.get(cv2.CAP_PROP_FPS))
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

frames = []
while True:
    ret, frame = cap.read()
    if not ret:
        break
    frames.append(frame)

cap.release()

reversed_frames = frames[::-1]

fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter('output_reverse_comparison.mp4', fourcc, fps, (width * 2, height))

for i in range(len(frames)):
    original_frame = frames[i]
    reverse_frame = reversed_frames[i]
    combined = np.hstack((original_frame, reverse_frame))
    out.write(combined)

    cv2.imshow('Original (Left) | Reversed (Right)', combined)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

out.release()
cv2.destroyAllWindows()

print("✅ Output video saved as 'output_reverse_comparison.mp4'")
