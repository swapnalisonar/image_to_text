from PIL import Image
import pytesseract

def extract_text_from_image(image_file):
    """Extract text from an image using Tesseract OCR."""
    img = Image.open(image_file)
    text = pytesseract.image_to_string(img)
    return text
