from flask import Flask, request, jsonify, abort, render_template
import cowsay

app = Flask(__name__)

def vacar(char, msg):
    return cowsay.get_output_string(char, msg)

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
    return jsonify(x)

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True, host = '0.0.0.0', port = 5000)