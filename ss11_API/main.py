from datetime import datetime

from fastapi import FastAPI, Depends, Request, status
from sqlalchemy.orm import Session

from .database import Base, engine, get_db
from .models import ParkingSlotModel
from .schema import ParkingSlotCreate
from .service import (
    create_parking_slot_service,
    get_all_parking_slots,
    get_parking_slot_by_id
)

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.post(
    "/parking-slots",
    status_code=status.HTTP_201_CREATED
)
def create_slot(
    request: Request,
    parking_slot: ParkingSlotCreate,
    db: Session = Depends(get_db)
):

    slot = create_parking_slot_service(parking_slot, db)

    return {
        "statusCode": 201,
        "message": "Thêm vị trí đỗ xe thành công",
        "error": None,
        "data": slot,
        "path": str(request.url.path),
        "timestamp": datetime.utcnow()
    }


@app.get("/parking-slots")
def get_all(
    request: Request,
    db: Session = Depends(get_db)
):

    return {
        "statusCode": 200,
        "message": "Lấy danh sách vị trí đỗ xe thành công",
        "error": None,
        "data": get_all_parking_slots(db),
        "path": str(request.url.path),
        "timestamp": datetime.utcnow()
    }


@app.get("/parking-slots/{slot_id}")
def get_detail(
    slot_id: int,
    request: Request,
    db: Session = Depends(get_db)
):

    slot = get_parking_slot_by_id(slot_id, db)

    return {
        "statusCode": 200,
        "message": "Lấy chi tiết vị trí đỗ xe thành công",
        "error": None,
        "data": slot,
        "path": str(request.url.path),
        "timestamp": datetime.utcnow()
    }