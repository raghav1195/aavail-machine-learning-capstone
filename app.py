from flask import Flask, request, jsonify
import joblib
app = Flask(__name__)

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    model = joblib.load('model/revenue_model.pkl')
    prediction = model.predict([data['features']])
    return jsonify({'prediction': prediction.tolist()})

if __name__ == '__main__':
    app.run(debug=True)
