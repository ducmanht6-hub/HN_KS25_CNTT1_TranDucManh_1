from sqlalchemy.orm import Session
from model import StudentModel
from schema import StudentCreate, StudentUpdate

def get_students(db: Session):
    return db.query(StudentModel).all()
    
def get_student_by_id(id: int, db: Session):
    return db.query(StudentModel).filter(StudentModel.id == id).all()
    
def create_student(db: Session):
    db.query(StudentCreate)
    
    new_student = StudentCreate(
        full_name = StudentCreate.full_name,
        class_name = StudentCreate.class_name,
        email = StudentCreate.email,
        phone_number = StudentCreate.phone_number
    )
    
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    
    return new_student

def update_student(id: int, db: Session):
    old = StudentModel
    db.query(StudentModel).filter(StudentUpdate.id == id).first()
    
    update = StudentUpdate(
        old.full_name == StudentUpdate.full_name,
        old.class_name == StudentUpdate.class_name,
        old.email == StudentUpdate.email,
        old.phone_number == StudentUpdate.phone_number
    )
    db.commit()
    db.refresh(update)
    
    return update

def del_student(id: int, db:Session):
    db.query(StudentModel).filter(StudentModel.id == id).first()
    StudentModel.remove(StudentModel)
    