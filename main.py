from fastapi import FastAPI
import json
app = FastAPI()

@app.get("/")
def hello():
    return{
        "message":"helloworld"
    }
@app.get("/view")
def getview():
    with open('patients.json','r') as f:
        data=json.load(f)
    return data

@app.get("/patients/{pateient_id}")
def get_patient(pateient_id:str):
    with open('patients.json','r') as f:
        data=json.load(f)
    if pateient_id in data:
        return data[pateient_id]
    return {"message":"patient not found"}