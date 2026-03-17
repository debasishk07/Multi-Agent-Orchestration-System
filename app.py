from flask import Flask, Response
from flask_cors import CORS 

app = Flask(__name__)

CORS(app)

@app.route("/", methods = ["GET"])
def home():
    return Response("Flask Server is running......", mimetype="text/plan")

if __name__ == "__main__":
    app.run(port = 11000)