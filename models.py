from pydantic import BaseModel

class CreateMarks(BaseModel):
    Name : str
    Maths : float
    Science : float
    English : float


class UpdateMarks(BaseModel):
    Name : str
    Maths : float
    Science : float
    English : float   
