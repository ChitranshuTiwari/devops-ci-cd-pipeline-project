from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello_world():
    return 'Hello, DevOps Portfolio Project!'

if __name__ == '__main__':
    # This runs the app on all available network interfaces (0.0.0.0)
    # and on port 5000.
    app.run(host='0.0.0.0', port=5000)