from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr, field_validator
import re

app = FastAPI()
participants = []

class Participant(BaseModel):
    name: str
    email: EmailStr
    event: str
    age: int

    @field_validator('name')
    def name_no_digits(cls, v):
        if re.search(r'\d', v):
            raise ValueError('Name must not contain digits')
        return v

    @field_validator('age')
    def age_range(cls, v):
        if not 12 <= v <= 120:
            raise ValueError('Age must be between 12 and 120')
        return v

@app.post("/participants/")
def add_participant(p: Participant):
    if any(x.email == p.email for x in participants):
        raise HTTPException(status_code=422, detail="Email already exists")
    participants.append(p)
    return {"message": "Added", "id": len(participants)}

@app.get("/participants/event/{event_name}")
def get_participants(event_name: str):
    return [p for p in participants if p.event == event_name]

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
