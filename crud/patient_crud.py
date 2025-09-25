from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import  AsyncSession
from models.patient import Patient


async def get_all_diabetes_patients(db: AsyncSession):
    try:
        result = await db.execute(select(Patient))
        patients = result.scalars().all()
        return patients
    except Exception as e:
        print(e)
        return []
    
async def create_or_update_patient(db: AsyncSession, patient: Patient):
    try:
        # Buscar paciente por identification_number
        result = await db.execute(
            select(Patient).where(Patient.identification_number == patient.identification_number)
        )
        db_patient = result.scalars().first()

        patient_data = dict(patient)

        if db_patient:
            for key, value in patient_data.items():
                setattr(db_patient, key, value)
        else:
            db_patient = Patient(**patient_data)
            db.add(db_patient)

        await db.commit()
        await db.refresh(db_patient)
        return db_patient

    except Exception as e:
        await db.rollback()
        raise HTTPException(status_code=500, detail=str(e))

    
async def get_diabetes_patient_by_id(id: str, db: AsyncSession):
    try:
        result = await db.execute(select(Patient).where(Patient.identification_number == id))
        patient = result.scalars().first()
        if not patient:
            return None
        return patient
    except Exception as e:
        print(e)
        return None
    