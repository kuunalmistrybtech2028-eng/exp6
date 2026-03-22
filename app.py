from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Name: Kuunal Mistry | App ID: 2410130"

if __name__ == "__main__":
    app.run(port=5000)