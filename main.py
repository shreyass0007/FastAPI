from fastapi import FastAPI, HTTPException, Path
import json
app=FastAPI()

def load_data():
    with open('patients.json','r') as f:
        data=json.load(f)
    return data
@app.get("/")
def hello():
    return {"message":"Patient Management System API"}

@app.get('/about')
def about():
    return {"message":"A fullly functional API for managing patient records, appointments, and medical history in a healthcare setting."}

@app.get('/view')
def view():
    data=load_data()
    return data

@app.get('/patient/{patient_id}')
def get_patient(patient_id:str):
    data=load_data()
    if patient_id in data:
            return data[patient_id]
        
    raise HTTPException(status_code=404,
                        detail=f"patient with id {patient_id} not found")


    
