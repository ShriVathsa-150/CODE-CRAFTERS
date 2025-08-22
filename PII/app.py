from flask import Flask, render_template, request, send_file
from pipeline import process_image
import os

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
OUTPUT_FOLDER = "processed_output"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/upload", methods=["POST"])
def upload():
    if "file" not in request.files:
        return "No file uploaded", 400
    file = request.files["file"]
    if file.filename == "":
        return "No selected file", 400
    
    input_path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(input_path)

    # Process image with text-based blurring
    output_path = process_image(input_path, OUTPUT_FOLDER, mask_method="blur")

    return send_file(output_path, mimetype="image/png")

if __name__ == "__main__":
    app.run(debug=True)
