from fastapi import HTTPException, status
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from .models import ParkingSlotModel
from .schema import ParkingSlotCreate


def create_parking_slot_service(
    parking_slot: ParkingSlotCreate,
    db: Session
):
    try:
        new_slot = ParkingSlotModel(
            slot_code=parking_slot.slot_code,
            zone_name=parking_slot.zone_name,
            max_weight=parking_slot.max_weight,
            is_available=parking_slot.is_available
        )

        db.add(new_slot)

        db.commit()

        db.refresh(new_slot)

        return new_slot

    except SQLAlchemyError:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Database Error"
        )


def get_all_parking_slots(db: Session):
    return db.query(ParkingSlotModel).all()


def get_parking_slot_by_id(slot_id: int, db: Session):
    slot = (
        db.query(ParkingSlotModel)
        .filter(ParkingSlotModel.id == slot_id)
        .first()
    )

    if slot is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Parking slot not found"
        )

    return slot