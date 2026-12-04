from flask import Flask, request
from markupsafe import escape

app = Flask(__name__)

@app.route('/')
def index():
    user_input = request.args.get('input', '')
    return f'<h1>{escape(user_input)}</h1>'

@app.after_request
def security_headers(resp):
    resp.headers['Content-Security-Policy'] = "default-src 'self'"
    resp.headers['X-Content-Type-Options'] = 'nosniff'
    resp.headers['X-Frame-Options'] = 'DENY'
    return resp

if __name__ == "__main__":
    app.run()