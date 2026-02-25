import requests

url = "http://127.0.0.1:8000/api/predict/lung"

data = {
    "age": 55,
    "gender": 1,
    "smoking_years": 25,
    "shortness_of_breath": 1,
    "chest_pain": 1,
    "fatigue": 1,
    "pollution_exposure": 1,
    "family_history": 1
}

r = requests.post(url, json=data)
print("STATUS:", r.status_code)
print("TEXT:", r.text)

