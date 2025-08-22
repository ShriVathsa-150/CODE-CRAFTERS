import os
import cv2
import numpy as np
import pytesseract
import re
from pytesseract import Output

# Set Tesseract path (adjust for your system)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def _preprocess_for_ocr(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray = cv2.bilateralFilter(gray, 9, 75, 75)
    return gray

def mask_regions(img, boxes, method="blur"):
    out = img.copy()
    for (x, y, w, h) in boxes:
        x, y, w, h = int(x), int(y), int(w), int(h)
        if method == "blur":
            roi = out[y:y+h, x:x+w]
            if roi.size == 0: 
                continue
            k = max(15, (min(w, h)//7)*2 + 1)
            roi = cv2.GaussianBlur(roi, (k, k), 0)
            out[y:y+h, x:x+w] = roi
    return out

# ---------------- Main Processing ---------------- #

def process_image(input_path, output_dir, mask_method="blur"):
    if not os.path.exists(input_path):
        img = np.zeros((500,500,3), dtype=np.uint8)
    else:
        img = cv2.imread(input_path)
        if img is None:
            img = np.zeros((500,500,3), dtype=np.uint8)

    ocr_img = _preprocess_for_ocr(img)

    try:
        ocr_data = pytesseract.image_to_data(
            ocr_img, 
            output_type=Output.DICT, 
            lang="eng", 
            config="--oem 3 --psm 6"
        )
    except:
        ocr_data = {"left":[], "top":[], "width":[], "height":[], "text":[]}

    # ---------------- Text-based detection ---------------- #
    patterns = [
        r"\b\d{4}\s\d{4}\s\d{4}\b",       # Aadhaar
        r"\b\d{10}\b",                     # Phone
        r"\b\d{2}/\d{2}/\d{4}\b",          # DOB
        r"[A-Z][a-z]+(?:\s[A-Z][a-z]+){0,3}"  # Simple Name heuristic
    ]

    boxes = []
    for i, text in enumerate(ocr_data['text']):
        if any(re.fullmatch(pat, text.strip()) for pat in patterns):
            x, y, w, h = ocr_data['left'][i], ocr_data['top'][i], ocr_data['width'][i], ocr_data['height'][i]
            boxes.append((x, y, w, h))

    # Expand boxes slightly for safety
    def expand(box, pad=6):
        x, y, w, h = box
        return (max(0, x-pad), max(0, y-pad), w+pad*2, h+pad*2)

    boxes = [expand(b) for b in boxes]

    # Mask regions
    if boxes:
        out_img = mask_regions(img, boxes, method=mask_method)
    else:
        out_img = cv2.GaussianBlur(img, (31,31), 0)

    # Save output
    os.makedirs(output_dir, exist_ok=True)
    base = os.path.basename(input_path)
    out_path = os.path.join(output_dir, f"masked_{base}")
    cv2.imwrite(out_path, out_img)

    return out_path
