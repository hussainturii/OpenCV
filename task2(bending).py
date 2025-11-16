import cv2
import numpy as np
import os # Import the os module

# Get the absolute path of the directory where the script is located
script_dir = os.path.dirname(os.path.abspath(__file__))

# Construct the full paths to the image files
main_img_path = os.path.join(script_dir, 'sunset.jpg')
watermark_path = os.path.join(script_dir, 'logo.png')

# Load the main image and the watermark image using the full paths
main_img = cv2.imread(main_img_path)
watermark = cv2.imread(watermark_path, cv2.IMREAD_UNCHANGED) # Load with alpha channel

# --- The rest of your code remains the same ---
# Ensure images are loaded
if main_img is None:
    print("Error: Could not load main image.")
    exit()
if watermark is None:
    print("Error: Could not load watermark image.")
    exit()

# Resize watermark if necessary (e.g., to 20% of main image width)
scale_percent = 20 # percent of original size
new_width = int(main_img.shape[1] * scale_percent / 100)
new_height = int(watermark.shape[0] * (new_width / watermark.shape[1]))
dim = (new_width, new_height)
resized_watermark = cv2.resize(watermark, dim, interpolation = cv2.INTER_AREA)

# --- Alpha Blending ---
if resized_watermark.shape[2] == 4:
    b, g, r, alpha = cv2.split(resized_watermark)
    overlay_color = cv2.merge((b, g, r))
    alpha_inv = cv2.bitwise_not(alpha)
    bg_roi = main_img[0:new_height, 0:new_width]
    img_bg_no_watermark = cv2.bitwise_and(bg_roi, bg_roi, mask=alpha_inv)
    watermark_fg = cv2.bitwise_and(overlay_color, overlay_color, mask=alpha)
    dst = cv2.add(img_bg_no_watermark, watermark_fg)
    main_img[0:new_height, 0:new_width] = dst
else:
    h_wm, w_wm = resized_watermark.shape[:2]
    roi = main_img[0:h_wm, 0:w_wm]
    alpha_blend = 0.5
    blended_img = cv2.addWeighted(roi, 1.0, resized_watermark, alpha_blend, 0)
    main_img[0:h_wm, 0:w_wm] = blended_img

cv2.imshow('Blended Image', main_img)
cv2.waitKey(0)
cv2.destroyAllWindows()