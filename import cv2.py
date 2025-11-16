import cv2
import numpy as np
import os

# Get the directory where the script is located
script_dir = os.path.dirname(os.path.abspath(__file__))

# Construct the full, absolute path to the images
main_img = os.path.join(script_dir, 'sunset.jpg')
watermark = os.path.join(script_dir, 'logo.png')

# Make sure your file path is correct
main_img1 = cv2.imread('sunset.jpg') 

# --- Add this check immediately after loading the image ---
if main_img1 is None:
    print("Error: The main image could not be loaded. Please check the file path and integrity.")
else:
    # Your image processing code now goes inside this 'else' block
    print("hellp")
    # ... and so on


# # Ensure images are loaded
# if main_img is None:
#     print("Error: Could not load main image.")
#     exit()
# if watermark is None:
#     print("Error: Could not load watermark image.")
#     exit()

# # Resize watermark if necessary (e.g., to 20% of main image width)
# scale_percent = 20 # percent of original size
# new_width = int(main_img.shape[1] * scale_percent / 100)
# new_height = int(watermark.shape[0] * (new_width / watermark.shape[1]))
# dim = (new_width, new_height)
# resized_watermark = cv2.resize(watermark, dim, interpolation = cv2.INTER_AREA)

# # --- Alpha Blending ---
# # Separate the alpha channel if it exists
# if resized_watermark.shape[2] == 4: # Check if it has an alpha channel (RGBA)
#     print("image has alpha")
#     b, g, r, alpha = cv2.split(resized_watermark)
#     overlay_color = cv2.merge((b, g, r))
#     alpha_inv = cv2.bitwise_not(alpha) # Invert the alpha channel for background

#     # Make the region for the watermark transparent in the main image
#     bg_roi = main_img[0:new_height, 0:new_width]
#     # Black out the area of the watermark in the main image
#     img_bg_no_watermark = cv2.bitwise_and(bg_roi, bg_roi, mask=alpha_inv)
#     # Add the watermark image in the desired location
#     watermark_fg = cv2.bitwise_and(overlay_color, overlay_color, mask=alpha)
#     # Put watermark in ROI
#     dst = cv2.add(img_bg_no_watermark, watermark_fg)
#     main_img[0:new_height, 0:new_width] = dst

# else: # If no alpha channel, use addWeighted for simple blending
#     # Resize watermark to match a portion of the main image
#     height_wm, width_wm = resized_watermark.shape[:2]
#     roi = main_img[0:height_wm, 0:width_wm] # Region of interest

#     # Simple blending with a weight
#     alpha_blend = 0.5 # Adjust this value for transparency
#     blended_img = cv2.addWeighted(roi, 1.0, resized_watermark, alpha_blend, 0)
#     main_img[0:h_wm, 0:w_wm] = blended_img

# cv2.imshow('Blended Image', main_img)
# cv2.waitKey(0)
# cv2.destroyAllWindows()