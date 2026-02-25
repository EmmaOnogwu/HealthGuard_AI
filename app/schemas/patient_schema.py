from pydantic import BaseModel

class LungInput(BaseModel):
    age: int
    gender: int  # 0=female, 1=male
    smoking_years: int
    shortness_of_breath: int
    chest_pain: int
    fatigue: int
    pollution_exposure: int
    family_history: int
