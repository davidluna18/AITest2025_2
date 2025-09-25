from sqlalchemy import Column, Integer, String, Numeric

from db.base import Base


class Patient(Base):
    __tablename__ = "patients"

    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    identification_number = Column(String(50), unique=True, nullable=False)
    pregnancies = Column(Integer)
    glucose = Column(Integer)
    bloodpressure = Column(Integer)
    skinthickness = Column(Integer)
    insulin = Column(Integer)
    bmi = Column(Numeric(5, 2))
    diabetespedigreefunction = Column(Numeric(6, 3))
    age = Column(Integer)

    def __repr__(self):
        return (f"<Patient(id={self.id}, name={self.first_name} {self.last_name}, "
                f"identification_number={self.identification_number}, "
                f"glucose={self.glucose}, age={self.age})>")
