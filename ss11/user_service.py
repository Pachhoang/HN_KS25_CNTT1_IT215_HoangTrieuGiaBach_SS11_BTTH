from sqlalchemy.orm import Session
from models import ParkingSlot
from schemas import ParkingSlotCreate

def create_slot(db: Session, slot_in: ParkingSlotCreate):
    db_slot = ParkingSlot(
        slot_code=slot_in.slot_code,
        zone_name=slot_in.zone_name,
        max_weight=slot_in.max_weight,
        is_available=slot_in.is_available
    )
    try:
        db.add(db_slot)
        db.commit()
        db.refresh(db_slot)
        return db_slot
    except Exception as i:
        db.rollback()
        raise i

def get_all_slots(db: Session):
    return db.query(ParkingSlot).all()

def get_slot_by_id(db: Session, slot_id: int):
    return db.query(ParkingSlot).filter(ParkingSlot.id == slot_id).first()