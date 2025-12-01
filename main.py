from fastapi import FastAPI,Depends
from database import engine,sessionLocal,get_db
from database_models import Marks,Base
from models import UpdateMarks,CreateMarks

app = FastAPI()

Base.metadata.create_all(engine)

@app.get("/")
def greet():
    return "Welcome"

@app.post("/Newstudent")
def add_new_student(stu : CreateMarks,db : sessionLocal = Depends(get_db)):
    Totals = stu.Maths+stu.Science+stu.English
    new_student = Marks(
        student_Name = stu.Name,
        Maths = stu.Maths,
        Science = stu.Science,
        English = stu.English,
        Total = Totals
    )
    db.add(new_student)
    db.commit()
    return f"Student Added Successfully"

@app.get("/getall")
def get_all_student(db:sessionLocal = Depends(get_db)):
    students = db.query(Marks).all()
    return students

@app.get("/get/{id}")
def get_by_id(id:int,db:sessionLocal = Depends(get_db)):
    student = db.query(Marks).filter(Marks.ID==id).first()
    return student

@app.put("/{id}")
def update_student(id:int , stu : UpdateMarks,db : sessionLocal = Depends(get_db)):
    student = db.query(Marks).filter(Marks.ID==id).first()
    if not student:
        return "Not Found"
    student.student_Name = stu.Name
    student.Maths = stu.Maths
    student.Science = stu.Science
    student.English = stu.English
    student.Total = stu.Maths + stu.Science + stu.English

    db.commit()
    return f"Student updated Successfully"

@app.delete("/student/{id}")
def update_student(id:int , stu : UpdateMarks,db : sessionLocal = Depends(get_db)):
    student = db.query(Marks).filter(Marks.ID==id).first()
    if not student:
        return "Not Found"
    db.delete(student)
    db.commit()
    return f"Student detele successfully"

@app.get("/student/top3")
def get_topper_student(db : sessionLocal = Depends(get_db)):
    top_3 = db.query(Marks).order_by(Marks.Total.desc()).limit(3).all()
    return top_3