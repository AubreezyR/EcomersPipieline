from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.models.event_models import EventRequest
from app.services.kinesis_service import send_to_kinesis


app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/events")
def receive_event(payload: EventRequest):
    print(payload)
    print(send_to_kinesis(payload.event))
    if send_to_kinesis(payload.event):
        return{
            "message": "Event received",
            "event_type": payload.event.event_type
        }
    raise HTTPException(
        status_code=500,
        detail="Failed to send event to Kinesis"
    )

