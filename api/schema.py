# api/schema.py
from pydantic import BaseModel

class PatientData(BaseModel):
    age: int
    gender: str
    smoking_years: int
    chronic_cough: int
    chest_pain: int
    weight_loss: int
    shortness_of_breath: int
    hemoptysis: int
    family_history: int
    occupational_exposure: int
    urban_exposure: int
