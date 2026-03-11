from flask import Flask, render_template, request, jsonify
from model import get_prediction
import traceback

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()
        metal = data.get('metal')
        date = data.get('date')

        ticker = 'GC=F' if metal == 'gold' else 'SI=F' if metal == 'silver' else None
        if not ticker:
            return jsonify({'error': 'Invalid metal'}), 400

        result = get_prediction(ticker, date)
        if result is None:
            return jsonify({'error': 'Could not fetch data'}), 500

        result['metal'] = metal
        result['target_date'] = date
        return jsonify(result)

    except Exception as e:
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, use_reloader=False)