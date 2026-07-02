from flask import Flask, request, jsonify
from model import model_predict
from logger import update_predict_log
import time

app = Flask(__name__)

@app.route('/predict', methods=['GET'])
def predict():
    """
    Expects GET request with query params:
    - country: str (e.g., 'all', 'uk', 'us', 'eire', 'germany')
    - views: float
    - duration: float
    """
    start_time = time.time()
    
    country = request.args.get('country', 'all')
    try:
        views = float(request.args.get('views', 50.0))
        duration = float(request.args.get('duration', 30.0))
    except ValueError:
        return jsonify({"error": "views and duration must be numbers"}), 400
        
    try:
        prediction = model_predict(country, views, duration)
        time_taken = round((time.time() - start_time) * 1000, 2)
        
        # Log the prediction
        update_predict_log(country, prediction, time_taken)
        
        return jsonify({
            "country": country,
            "prediction": prediction,
            "time_ms": time_taken
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8080, debug=True)
