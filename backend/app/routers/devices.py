from datetime import datetime, timezone
from fastapi import APIRouter, HTTPException
from app.schemas import DeviceCreate
from app.database import homes, devices

router = APIRouter()
@router.post("/homes/{home_id}/devices")
def register_device(home_id: int, data: DeviceCreate):
    if not any(home["id"] == home_id for home in homes):
        raise HTTPException(status_code=404, detail="Home not found")
    if any(device["id"] == data.device_id for device in devices):
        raise HTTPException(status_code=400, detail="Device already Registered")
    new_device = {
        "id": data.device_id,
        "home_id": home_id,
        "name": data.name.strip(),
        "type": data.type,
        "room": data.room,
        "enabled": True,
        "registered_at": datetime.now(timezone.utc).isoformat()
    }
    devices.append(new_device)
    return new_device
@router.get("/homes/{home_id}/devices")
def get_home_devices(home_id: int):
    return [device for device in devices if device["home_id"] == home_id]
