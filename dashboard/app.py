from flask import Flask, render_template
from data_provider import dataProvide
dp=dataProvide()

app = Flask(__name__)

@app.route("/")
def home():
    logs = dp.read_files()
    summary = dp.extract_summary(logs)

    return render_template("index.html", summary=summary)

if __name__ == "__main__":
    app.run(debug=True)