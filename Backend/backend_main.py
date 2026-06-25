import joblib 
from village_weather import get_weather  
from soil_converter import getsoildata

model = joblib.load("crop_model.pkl")

def encode_season(season):
    season_map = {
        "summer":0,
        "winter":1,
        "monsoon":2
    }
    return season_map.get(season.lower(),0)

def encode_water(water):
    water_map = {
        "low":0,
        "medium":1,
        "high":2
    }
    return water_map.get(water.lower(),1)

def recommend_crops(soil, village, season, water, api_key):
    N,P,K,pH = getsoildata(soil)
    temperature, humidity, rainfall = get_weather(village, api_key)

    season_val = encode_season(season)
    water_val = encode_water(water)

    features = [
        N,P,K,pH,
        temperature,
        humidity,
        rainfall
    ]

    probabilities = model.predict_proba([features])[0]
    crops = model.classes_
    crop_prob = list(zip(crops, probabilities))
    crop_prob.sort(key=lambda x: x[1], reverse=True)
    top_crops = crop_prob[:5]
    return top_crops