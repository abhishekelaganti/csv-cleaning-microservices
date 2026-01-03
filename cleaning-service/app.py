from flask import Flask, request, send_file
import pandas as pd

app = Flask(__name__)

@app.route("/clean", methods=["POST"])
def clean_csv():
    file = request.files["file"]
    df = pd.read_csv(file)

    df.drop_duplicates(inplace=True)
    df.fillna("", inplace=True)

    output = "cleaned.csv"
    df.to_csv(output, index=False)

    return send_file(output, as_attachment=True)

app.run(host="0.0.0.0", port=5001)
