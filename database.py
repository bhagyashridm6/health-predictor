from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker

engine = create_engine("sqlite:///patients.db")

Base = declarative_base()


class Patient(Base):
    __tablename__ = "patients"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    dob = Column(String)
    email = Column(String)
    glucose = Column(Float)
    haemoglobin = Column(Float)
    cholesterol = Column(Float)
    remarks = Column(String)


Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()