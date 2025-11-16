import cv2 # Imports the OpenCV library for computer vision tasks.
import numpy as np # Imports NumPy, a library for numerical operations, often used with OpenCV.
import matplotlib.pyplot as mpt # Imports Matplotlib for plotting and displaying images.

def denoise_image(image_path):
    """
    A function that reads an image, applies different denoising filters,
    and displays the results.
    """
    # Reads the image from the specified file path into a NumPy array.
    noisy_image = cv2.imread(image_path)
    # Converts the color format from BGR (OpenCV's default) to RGB for Matplotlib display.
    noisy_image_rgb = cv2.cvtColor(noisy_image, cv2.COLOR_BGR2RGB)

    # Applies a Gaussian blur filter to the image for smoothing.
    # The (5,5) is the kernel size, and 0 is the standard deviation.
    gussian_denoised_image = cv2.GaussianBlur(noisy_image, (5, 5), 0)
    # Converts the Gaussian blurred image from BGR to RGB.
    gussian_denoised_image_rgb = cv2.cvtColor(gussian_denoised_image, cv2.COLOR_BGR2RGB)

    # Applies a median blur filter. It replaces each pixel's value with the median
    # of the surrounding pixels in a 5x5 area.
    median_denoised = cv2.medianBlur(noisy_image, 5)
    # Converts the median blurred image from BGR to RGB.
    median_denoised_img_rgb = cv2.cvtColor(median_denoised, cv2.COLOR_BGR2RGB)

    # Applies a bilateral filter. It blurs an image while preserving edges.
    # The parameters control the filtering: 9 (kernel size), 75 (color sigma), 75 (space sigma).
    biletral_denoised_image = cv2.bilateralFilter(noisy_image, 9, 75, 75)
    # Converts the bilateral filtered image from BGR to RGB.
    biletral_denoised_image_rgb = cv2.cvtColor(biletral_denoised_image, cv2.COLOR_BGR2RGB)

    # Creates a new figure for plotting with a specific size.
    mpt.figure(figsize=(15, 10))
    # Creates the first subplot in a 2x2 grid.
    mpt.subplot(2, 2, 1)
    # Sets the title for the first subplot.
    mpt.title("Noisy Image")
    # Displays the original image.
    mpt.imshow(noisy_image_rgb)
    # Hides the x and y axes.
    mpt.axis("off")

    # Creates the second subplot in a 2x2 grid.
    mpt.subplot(2, 2, 2)
    # Sets the title for the second subplot.
    mpt.title("Blur Image")
    # Displays the Gaussian blurred image.
    mpt.imshow(gussian_denoised_image_rgb)
    # Hides the x and y axes.
    mpt.axis("off")

    # Creates the third subplot in a 2x2 grid.
    mpt.subplot(2, 2, 3)
    # Sets the title for the third subplot.
    mpt.title("Median blurr Image")
    # Displays the median blurred image.
    mpt.imshow(median_denoised_img_rgb)
    # Hides the x and y axes.
    mpt.axis("off")

    # Creates the fourth subplot in a 2x2 grid.
    mpt.subplot(2, 2, 4)
    # Sets the title for the fourth subplot.
    mpt.title("Biletral filter Image")
    # Displays the bilateral filtered image.
    mpt.imshow(biletral_denoised_image_rgb)
    # Hides the x and y axes.
    mpt.axis("off")

    # Displays the entire figure with all subplots.
    mpt.show()

# Calls the function with different image filenames to process them.
denoise_image("noise1.jpeg")
denoise_image("noise2.jpeg")
denoise_image("noise3.jpeg")

# Why Use Median and Bilateral Filters?

# Median Filter
#  The median filter is highly effective for removing **salt-and-pepper noise**, which appears as random black or white dots on an image.
#  Unlike a simple average (like in a box filter or Gaussian blur), the median filter replaces the central pixel's value 
#  with the median of its neighbors. This means that an outlier value (like a bright white dot in a dark area) is completely
#  ignored and replaced by a more typical value from the surrounding pixels. This process effectively removes noise while
#  preserving sharp edges better than a simple averaging filter. 

# Bilateral Filter
# The bilateral filter is an advanced denoising method that excels at reducing noise while
# strongly preserving edges. It does this by considering two factors: the spatial distance between pixels and the 
# intensity (or color) difference. A pixel's value is only averaged with its neighbors if they are both spatially close 
# and have similar color values. This prevents blurring across edges, making it ideal for images where you need to remove 
# noise but want to keep the important details, like the outlines of objects, crisp and clear.








# import cv2
# import numpy as np
# import matplotlib.pyplot as mpt



# def denoise_image (image_path):
#     noisy_image = cv2.imread(image_path)
#     noisy_image_rgb = cv2.cvtColor(noisy_image, cv2.COLOR_BGR2RGB) # changes color to RGB

#     gussian_denoised_image = cv2.GaussianBlur(noisy_image, (5,5), 0) # selects 
#     gussian_denoised_image_rgb = cv2.cvtColor(gussian_denoised_image, cv2.COLOR_BGR2RGB) # converts gussain image to rgb

#     median_denoised = cv2.medianBlur(noisy_image, 5) # mean values of all the pixels 
#     median_denoised_img_rgb = cv2. cvtColor(median_denoised, cv2.COLOR_BGR2RGB)

#     biletral_denoised_image = cv2.bilateralFilter(noisy_image, 9, 75, 75)
#     biletral_denoised_image_rgb = cv2.cvtColor(biletral_denoised_image, cv2.COLOR_BGR2RGB)

#     mpt.figure(figsize=(15, 10))
#     mpt.subplot(2, 2, 1)
#     mpt.title("Noisy Image")
#     mpt.imshow(noisy_image_rgb)
#     mpt.axis("off")

#     mpt.subplot(2, 2, 2)
#     mpt.title("Blur Image")
#     mpt.imshow(gussian_denoised_image_rgb)
#     mpt.axis("off")

#     mpt.subplot(2, 2, 3)
#     mpt.title("Median blurr Image")
#     mpt.imshow(median_denoised_img_rgb)
#     mpt.axis("off")

#     mpt.subplot(2, 2, 4)
#     mpt.title("Biletral filter Image")
#     mpt.imshow(biletral_denoised_image_rgb)
#     mpt.axis("off")

#     mpt.show()


# denoise_image("noise1.jpeg")
# denoise_image("noise2.jpeg")
# denoise_image("noise3.jpeg")