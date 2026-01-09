from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def hello():
    return "Witaj! To jest projekt DevOps. Wersja aplikacji: 1.0"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
