import re

# Optional: keep for advanced name/SSN detection
try:
    import spacy
    NER = spacy.load("en_core_web_sm")
except Exception:
    NER = None

SSN_REGEX = re.compile(r"\b\d{3}-\d{2}-\d{4}\b")

def find_ssn_boxes(ocr_data):
    boxes = []
    n = len(ocr_data.get("text", []))
    line_map = {}
    for i in range(n):
        txt = ocr_data["text"][i]
        if txt.strip() == "":
            continue
        line_no = (ocr_data.get("block_num",[None]*n)[i], ocr_data.get("par_num",[None]*n)[i], ocr_data.get("line_num",[None]*n)[i])
        line_map.setdefault(line_no, []).append(i)
    for inds in line_map.values():
        line_text = " ".join(ocr_data["text"][i] for i in inds)
        if SSN_REGEX.search(line_text):
            xs = [ocr_data["left"][i] for i in inds]
            ys = [ocr_data["top"][i] for i in inds]
            xe = [ocr_data["left"][i] + ocr_data["width"][i] for i in inds]
            ye = [ocr_data["top"][i] + ocr_data["height"][i] for i in inds]
            boxes.append((min(xs), min(ys), max(xe)-min(xs), max(ye)-min(ys)))
    return boxes

def find_name_boxes(ocr_data, detect_names_mode="auto"):
    # optional advanced name detection (spaCy or rules)
    return []
