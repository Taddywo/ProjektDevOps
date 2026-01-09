from flask import Flask, jsonify
from flask_cors import CORS
import random

app = Flask(__name__)
CORS(app)

quotes = [
    {"txt": "Działa u mnie!", "author": "Anonimowy Programista"},
    {"txt": "Premiera w piątek to proszenie się o kłopoty.", "author": "Zasada DevOps"},
    {"txt": "Docker to nie magia, to tylko Linux w pudełku.", "author": "Szkoleniowiec"},
    {"txt": "Jeden bug mniej, dwa nowe w jego miejsce.", "author": "Życie"},
    {"txt": "To nie błąd, to nieudokumentowana funkcja.", "author": "Klasyk"}
]

@app.route('/api/quote')
def get_quote():
    return jsonify(random.choice(quotes))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
