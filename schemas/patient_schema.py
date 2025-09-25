from pydantic import BaseModel
from typing import Optional

class PatientData(BaseModel):
    first_name: str
    last_name: str
    identification_number: str
    pregnancies: Optional[int] = None
    glucose: Optional[int] = None
    bloodpressure: Optional[int] = None
    skinthickness: Optional[int] = None
    insulin: Optional[int] = None
    bmi: Optional[float] = None
    diabetespedigreefunction: Optional[float] = None
    age: Optional[int] = None

class PatientByNumberID(BaseModel):
    identification_number: str