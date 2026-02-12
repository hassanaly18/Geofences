from flask import Flask
from datetime import datetime

app = Flask(__name__)

file = "attendance.txt"

def log_event(event):
    with open(file, "a") as f:
        f.write(f"{event} - {datetime.now()} \n")

@app.route("/checkin")
def checkin():
    log_event("CHECK-IN")
    return "check in recorded"

@app.route("/checkout")
def checkout():
    log_event("CHECK-OUT")
    return "check out recorded"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)