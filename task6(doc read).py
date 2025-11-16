import cv2
import numpy as np
import pytesseract as tess
tess.pytesseract.tesseract_cmd = r'C:\Users\DELL\AppData\Local\Programs\Tesseract-OCR\tesseract.exe'


def extract_text_from_document(image_path):
    """
    Loads a document image, preprocesses it, and extracts text using OCR.
    """
    # 1. Load the image
    img = cv2.imread("photo1.jpg")
    if img is None:
        print(f"Error: Could not load image at {image_path}")
        return None

    # 2. Preprocessing
    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # Apply binary thresholding
    # The parameters (e.g., 0, 255) may need to be adjusted for different lighting conditions
    # Use ADAPTIVE_THRESH_GAUSSIAN_C for better results on varying backgrounds
    binary_img = cv2.adaptiveThreshold(gray, 500, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                   cv2.THRESH_BINARY, 11, 2)
    
    # Define a kernel for morphological operations
    kernel = np.ones((1, 1), np.uint8)

    # Use 'opening' to remove noise
    denoised_img = cv2.morphologyEx(binary_img, cv2.MORPH_OPEN, kernel)

    text = tess.image_to_string(denoised_img)

    # Invert the image if needed (Tesseract works well with dark text on a light background)
    binary_img = cv2.bitwise_not(binary_img)

    # 3. Extract text using pytesseract
    text = tess.image_to_string(binary_img)
    
    # 4. Display the preprocessed image for verification
    cv2.imshow("Preprocessed Document", binary_img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    
    return text

# --- How to run the project ---
document_image_path = 'document.png'  # Make sure this file exists in your directory
extracted_text = extract_text_from_document(document_image_path)

if extracted_text:
    print("--- Extracted Text ---")
    print(extracted_text)