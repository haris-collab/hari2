from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def hello_world():
    # Return the required text, plus some dynamic info
    return f"BlueWave Flask Service Active. Host: {os.environ.get('HOSTNAME', 'Unknown')}"

if __name__ == '__main__':
    # Flask typically runs on port 5000 internally
    app.run(debug=True, host='0.0.0.0', port=5000)
