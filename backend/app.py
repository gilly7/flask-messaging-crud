from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Enable CORS

# In-memory data storage
messages = []

@app.route('/api/messages', methods=['GET'])
def get_messages():
    return jsonify(messages)

@app.route('/api/messages', methods=['POST'])
def post_message():
    data = request.get_json()
    message = {
        "id": len(messages) + 1,
        "author": data.get("author"),
        "content": data.get("content")
    }
    messages.append(message)
    return jsonify(message), 201

if __name__ == '__main__':
    app.run(port=5000, debug=True)
