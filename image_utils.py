import cv2
import numpy as np

def load_image(uploaded_file):
    """
    Loads an uploaded file into an OpenCV BGR image.
    If the image is already color, it converts it to grayscale and back to BGR 
    so it acts like a black and white image ready for colorization.
    """
    try:
        file_bytes = np.asarray(bytearray(uploaded_file.read()), dtype=np.uint8)
        img = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)
        
        if img is None:
            raise ValueError("Unsupported or corrupted image file.")
            
        # Force to grayscale and back to BGR to ensure no color info remains,
        # meeting the requirement: "If a color photo is uploaded, convert it to grayscale before colorization."
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        bgr_gray = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
        
        return bgr_gray
    except Exception as e:
        raise ValueError(f"Could not read image: {e}")
