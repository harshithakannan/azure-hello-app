from flask import Flask
import datetime

app = Flask(__name__)

@app.route("/")
def home():
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return f"<h1>Hello from Azure!</h1><p>Current time: {now}</p>"

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
