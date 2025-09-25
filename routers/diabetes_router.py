from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.ext.asyncio import  AsyncSession
from crud.patient_crud import get_diabetes_patient_by_id
from db.session import get_db
from schemas.patient_schema import PatientByNumberID, PatientData
from services.diabetes_service import diabetes_prediction

router = APIRouter()

@router.post("/predict")
async def patient_predict(data: PatientData):

    prediction = diabetes_prediction(data)
    print("prediction: ",prediction)

    return {'prediction': prediction}

@router.post("/predict_by_identification")
async def patient_predict(data: PatientByNumberID,  db: AsyncSession = Depends(get_db)):

    patient = await get_diabetes_patient_by_id(id=data.identification_number, db=db)
   
    if not patient:
        return {"error": "Patient not found"}
    
    print(patient.identification_number)

    prediction =  diabetes_prediction(patient)
    print("prediction: ",prediction)

    return {'prediction': prediction}