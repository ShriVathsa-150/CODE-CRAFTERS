# PII Masking Tool (Hackathon)

## Requirements
- Python 3.9+
- Tesseract OCR (system install)
  - Windows: install from https://github.com/UB-Mannheim/tesseract/wiki
  - macOS: `brew install tesseract`
  - Ubuntu: `sudo apt install tesseract-ocr`
- (Optional) GPU / heavy models not required

## Setup
1. Clone or create project folder and put files as listed.
2. Create & activate venv:
   - Windows (PowerShell):
     ```
     python -m venv .venv
     .venv\Scripts\Activate.ps1
     ```
   - macOS/Linux:
     ```
     python3 -m venv .venv
     source .venv/bin/activate
     ```
3. Install Python deps:
4. Install spaCy model:
5. If Tesseract isn't on PATH (Windows), set env var or edit `pii/pipeline.py` to set `pytesseract.pytesseract.tesseract_cmd`.


