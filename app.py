from flask import Flask, jsonify
import random

app = Flask(__name__)

# home route
@app.route('/')
def home():
    return "Welcome to the Flask API!"  

@app.route('/api/data', methods=['GET'])
def get_data():
    sample_data = {
        "id": random.randint(1, 1000),
        "name": f"Item {random.randint(1, 1000)}",
        "description": f"Random value: {random.random()}"
    }
    return jsonify(sample_data)

if __name__ == '__main__':
    app.run(debug=True)