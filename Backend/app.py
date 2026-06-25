from flask import Flask, request, jsonify, send_from_directory
from backend_main import recommend_crops
import os

app = Flask(__name__, static_folder='../Frontend', template_folder='../Frontend')
API_KEY = os.getenv("WEATHER_API_KEY")

@app.route("/")
@app.route("/index.html")
def home():
    return send_from_directory('../Frontend', 'index.html')

@app.route("/results.html")
def results():
    return send_from_directory('../Frontend', 'results.html')

@app.route('/<path:path>')
def send_static(path):
    return send_from_directory('../Frontend', path)

@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()
        if not data:
            return jsonify({"error": "No JSON data"}), 400
            
        soil = data.get("soil", "Loamy")
        village = data.get("village", "Delhi")
        season = data.get("season", "summer")
        water = data.get("water", "medium")
        
        print(f" Predicting: soil={soil}, village={village}")
        crops = recommend_crops(soil, village, season, water, API_KEY)
        return jsonify({"crops": crops})
        
    except Exception as e:
        print(f" ERROR: {e}")
        return jsonify({"error": str(e), "crops": []}), 400

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0')