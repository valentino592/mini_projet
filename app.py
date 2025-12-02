from flask import Flask, jsonify
import random

app = Flask(__name__)

quotes = [
    "Le succès appartient à ceux qui osent.",
    "La simplicité est la sophistication suprême.",
    "Ne rêve pas ta vie, vis tes rêves.",
    "Code, build, repeat!"
]

@app.route('/quote')
def get_quote():
    return jsonify({"quote": random.choice(quotes)})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
