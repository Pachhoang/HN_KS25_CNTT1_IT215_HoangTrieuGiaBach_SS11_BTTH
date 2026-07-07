from fastapi import FastAPI, Depends, Request, status
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from datetime import datetime

from database import engine, Base, LocalSession
from schemas import ParkingSlotCreate
import user_service

Base.metadata.create_all(bind=engine)
app = FastAPI()

def get_db():
    db = LocalSession()
    try:
        yield db
    finally:
        db.close()

def make_response(status_code: int, message: str, path: str, data: any = None, error: str = None):
    return JSONResponse(
        status_code=status_code,
        content={
            "statusCode": status_code,
            "message": message,
            "error": error,
            "data": data,
            "path": path,
            "timestamp": datetime.now()
        }
    )

@app.post("/parking-slots", status_code=status.HTTP_201_CREATED)
def create_parking_slot(request: Request, slot_in: ParkingSlotCreate, db: Session = Depends(get_db)):
    try:
        db_slot = user_service.create_slot(db, slot_in)
        
        data_res = {
            "id": db_slot.id,
            "slot_code": db_slot.slot_code,
            "zone_name": db_slot.zone_name,
            "max_weight": db_slot.max_weight,
            "is_available": db_slot.is_available
        }
        
        return make_response(
            status_code=201,
            message="Thêm vị trí đỗ xe thành công",
            path=request.url.path,
            data=data_res
        )
    except Exception as e:
        return make_response(
            status_code=400,
            message="Không thể thêm vị trí đỗ xe",
            path=request.url.path,
            error=str(e)
        )

@app.get("/parking-slots")
def get_all_parking_slots(request: Request, db: Session = Depends(get_db)):
    slots = user_service.get_all_slots(db)
    
    data_res = [
        {
            "id": slot.id,
            "slot_code": slot.slot_code,
            "zone_name": slot.zone_name,
            "max_weight": slot.max_weight,
            "is_available": slot.is_available
        }
        for slot in slots
    ]
    
    return make_response(
        status_code=200,
        message="Lấy danh sách vị trí đỗ thành công",
        path=request.url.path,
        data=data_res
    )

@app.get("/parking-slots/{slot_id}")
def get_parking_slot_detail(slot_id: int, request: Request, db: Session = Depends(get_db)):
    slot = user_service.get_slot_by_id(db, slot_id)
    
    if not slot:
        return make_response(
            status_code=404,
            message="Không tìm thấy bãi đỗ",
            path=request.url.path,
            error="Not Found"
        )
        
    data_res = {
        "id": slot.id,
        "slot_code": slot.slot_code,
        "zone_name": slot.zone_name,
        "max_weight": slot.max_weight,
        "is_available": slot.is_available
    }
    
    return make_response(
        status_code=200, 
        message="Lấy chi tiết vị trí đỗ thành công", 
        path=request.url.path,
        data=data_res
    )