from flask import Flask
import requests

app = Flask(__name__)


@app.route("/")
def hello_world():
    return "Hello, Flanders Make! Welcome to the 2025 Scientific Conference!"


if __name__ == "__main__":
    app.run(debug=True)
