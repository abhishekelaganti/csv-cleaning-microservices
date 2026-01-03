from flask import Flask, request, send_file, send_from_directory
import requests

app = Flask(__name__)

@app.route("/")
def home():
    return send_from_directory(".", "index.html")


@app.route("/process", methods=["POST"])
def process_csv():
    file = request.files["file"]

    clean = requests.post(
        "http://cleaning-service:5001/clean",
        files={"file": file}
    )

    return clean.content, 200, {
        "Content-Disposition": "attachment; filename=cleaned.csv"
    }

app.run(host="0.0.0.0", port=8000)
