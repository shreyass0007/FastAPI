from fastapi import FastAPI, HTTPException,Query, Path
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

@app.get('/sort')
def sort_patients(sort_by:str=Query(...,description='Sort on the basis of height, weight or bmi'),order:str=Query('asc',description='Sort ORder can be either asc or desc')):
     valid_Fields=['height','weight','bmi']
     if sort_by not in valid_Fields:
          raise HTTPException(status_code=400,
                              detail=f"Invalid sort_by value. Must be one of {valid_Fields}")
     if order not in ['asc','desc']:
          raise HTTPException(status_code=400,
                              detail=f"Invalid order value. Must be either 'asc' or 'desc'")
     sort_order=True if order=='desc' else False
     data=load_data()
     sorted_data=sorted(data.values(),key=lambda x:x.get(sort_by,0),reverse=sort_order)

     return sorted_data
     
    
     

      
     


    
