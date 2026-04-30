from pydantic import BaseModel, validator
from typing import Literal

class PredictionInput(BaseModel):
    TV: float
    Radio: float
    Social_Media: float
    Influencer: Literal["Mega", "Macro", "Micro", "Nano"]
    
    @validator('TV', 'Radio', 'Social_Media')
    def check_positive(cls, v):
        if v < 0:
            raise ValueError('Budget must be positive')
        return v

class PredictionOutput(BaseModel):
    prediction: float
    unit: str
    confidence: float = None