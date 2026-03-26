from flask import Flask, request, jsonify
from flask_cors import CORS
from geopy.geocoders import Nominatim

app = Flask(__name__)
CORS(app)

geolocator = Nominatim(user_agent="earthquake_app")

@app.route('/')
def home():
    return "Server is running"

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()
        location_name = data.get('location')

        if not location_name:
            return jsonify({"error": "No location provided"})

        location = geolocator.geocode(location_name)

        if location is None:
            return jsonify({"error": "Location not found"})

        latitude = location.latitude
        longitude = location.longitude

        # ✅ Improved realistic logic (India seismic zones)
        if 26 <= latitude <= 36:
            risk = "High"       # Himalayan region
        elif 20 <= latitude < 26:
            risk = "Medium"     # Central India
        else:
            risk = "Low"        # South India (like Thanjavur, Chennai)

        return jsonify({
            "location": location_name,
            "latitude": latitude,
            "longitude": longitude,
            "risk": risk
        })

    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == "__main__":
    app.run(debug=True)