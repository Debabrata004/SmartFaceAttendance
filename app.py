from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Smart Face Recognition Attendance System"

if __name__ == "__main__":
    app.run(debug=True)