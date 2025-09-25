
from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.ext.asyncio import  AsyncSession
from crud.patient_crud import create_or_update_patient, get_all_diabetes_patients, get_diabetes_patient_by_id
from db.session import get_db
from schemas.patient_schema import PatientData

router = APIRouter()

@router.get("/diabetes-patients")
async def list_diabetes_patients(db: AsyncSession = Depends(get_db)):
    patients = await get_all_diabetes_patients(db)
    for patient in patients:
        print(patient.first_name)

    return {"patients": patients}

@router.post("/patient")
async def patient_data(data: PatientData, db: AsyncSession = Depends(get_db)):

    print("patient_data init "+data.identification_number)

    patient = await create_or_update_patient(db, data)

    return {"patient": patient}