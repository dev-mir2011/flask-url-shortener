from flask import Flask

from routes.api import api

app = Flask(__name__)

api(app)


if __name__ == "__main__":
    app.run(debug=True, host="localhost", port=5000)