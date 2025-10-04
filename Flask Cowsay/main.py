from flask import Flask, request, jsonify, abort, render_template
from collections import deque
from datetime import datetime
import cowsay

app = Flask(__name__)
history = deque(maxlen=5)

def vacar(char, msg):
    return cowsay.get_output_string(char, msg)

def add_hist(msg, char, method):
    history.appendleft({
        'msg': msg,
        'char': char,
        'when': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'method': method
    })

@app.get('/api/cowsay')
def api_cowsay_get():
    char = request.args.get('char')
    msg = request.args.get('msg')

    if not(char) or not(msg):
        abort(400, 'char e msg são obrigatórios')

    art = vacar(char, msg)
    
    x = {
        'method': 'POST',
        'char': char,
        'msg': msg,
        'art': art
    }
    add_hist(msg, char, method='GET')
    return jsonify(x)

@app.post('/api/cowsay')
def api_cowsay_post():
    msg = request.form.get('msg')
    char = request.form.get('char')

    if not(char) or not(msg):
        abort(400, 'char e msg são obrigatórios')

    art = vacar(char, msg)
    
    x = {
        'method': 'GET',
        'char': char,
        'msg': msg,
        'art': art
    }
    add_hist(msg, char, method='POST')
    return jsonify(x)

@app.get('/api/history')
def api_history():
    return jsonify(list(history))

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True, host = '0.0.0.0', port = 5000)