from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def hello_http():
    name = request.args.get('name', 'Student')
    return f'Hello, {name}! Cloud Function is working.'