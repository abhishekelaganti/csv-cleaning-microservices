from flask import Flask, request, jsonify
import os

app = Flask(__name__)
os.makedirs("uploads", exist_ok=True)

@app.route("/upload", methods=["POST"])
def upload_csv():
    file = request.files["file"]
    path = f"uploads/{file.filename}"
    file.save(path)
    return jsonify({"message": "File uploaded", "filename": file.filename})

app.run(host="0.0.0.0", port=5000)
