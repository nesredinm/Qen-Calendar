from fastapi import FastAPI 

app = FastAPI()

@app.get("/")
def hero():
    return {"welcome": "Welcome to Dentist Booking Page"}

@app.get("/appointments")
def get_appointments ():
    return {"appointments":[]}


@app.get ("/appointments/{appointment_id}")
def get_appointment (appointment_id):
    return ({"appointment_id" : appointment_id}) 


@app.post("/appointments")
def create_appointment (name: str, time:str): 
    return {"name": name, "time":time}