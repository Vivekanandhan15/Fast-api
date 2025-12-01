from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column,Float,Integer,String

Base = declarative_base()

class Marks(Base):

    __tablename__ = "Student_Marks"


    ID = Column(Integer,primary_key=True)
    student_Name = Column(String)
    Maths = Column(Float)
    Science = Column(Float)
    English  = Column(Float)
    Total  = Column(Float)