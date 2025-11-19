from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return render_template("index.html")
  

@app.route('/api/convert')
def convert():
    amount = request.args.get('amount', type=float)
    from_currency = request.args.get('from', 'INR')
    to_currency = request.args.get('to', 'USD')
    
    if not amount:
        return jsonify({'error': 'Amount is required'}), 400
    
    try:
        response = requests.get(
            f'https://api.frankfurter.dev/v1/latest?base={from_currency}&symbols={to_currency}'
        )
        data = response.json()
        
        rate = data['rates'][to_currency]
        converted = round(amount * rate, 2)
        
        return jsonify({
            'amount': amount,
            'from': from_currency,
            'to': to_currency,
            'rate': rate,
            'converted': converted
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/rates')
def get_rates():
    base = request.args.get('base', 'INR')
    
    try:
        response = requests.get(f'https://api.frankfurter.dev/v1/latest?base={base}')
        data = response.json()
        return jsonify(data)
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True)
