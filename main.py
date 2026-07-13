from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from schema import StudentCreate, StudentUpdate, StudentResponse
import service

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Student API")

@app.get('/')
def home():
    return {'message': 'API đang chạy!'}

@app.get('/students')
def get_students(db: Session = Depends(get_db)):
    return {'message': 'Lấy danh sách sinh viên thành công!',
            'data': service.get_students(db=db)}

# @app.get('/students/search')

@app.get('/students/{student_id}', response_model=StudentResponse)
def get_student_by_id(id:int, db:Session=Depends(get_db)):
    student = service.get_student_by_id(db=db, id=id) 
    
    if not student:
        raise HTTPException(
             status_code=404,
             detail='Không tìm thấy thông tin sinh viên!'
        )

@app.post('/students', response_model=StudentCreate, status_code=201)
def create_student(db: Session = Depends(get_db)):
    new_student = service.create_student(db=db)
    
    if not new_student:
        raise HTTPException(
            status_code=404,
            detail='Không tìm thấy sinh viên!'
        )
        
    return {'message': 'Khởi tạo sinh viên thành công!','data': new_student}


@app.put('/students/{student_id}', response_model=StudentUpdate)
def update_student(id: int, db: Session = Depends(get_db)):
    update = service.update_student(db=db, id=id)
    
    if not update:
        raise HTTPException(
            status_code=404,
            detail='Không tìm thấy thông tin sinh viên!'
        )
    return {'message': 'Cập nhật sinh viên thành công!','data': update}
    
@app.delete('/students/{student_id}')
def delete_student(id: int, db: Session = Depends(get_db)):
    delete = service.del_student(id=id,db=db)
    
    if not delete:
        raise HTTPException(
            status_code=404,
            detail='Không tìm thấy thông tin sinh viên!'
        )
    return {'message': 'Cập nhật sinh viên thành công!','data': delete}