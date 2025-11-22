from fastapi import FastAPI 
from pydantic import BaseModel 
import pandas as pd 
import joblib 

app = FastAPI() 

class  InputData ( BaseModel ): 
    experience_level: str
    employment_type: str
    remote_ratio: str
    company_size: str
    job_category: str
    
model = joblib.load( 'price_pipe.joblib' ) 

@app.get( "/" ) 
async  def  read_root (): 
    return { "health_check" : "OK" , "model_version" : 1 } 

@app.post( "/predict" ) 
async  def  predict ( input_data: InputData ): 
    
        df = pd.DataFrame([input_data.model_dump().values()], 
                          columns=input_data.model_dump().keys()) 
        pred = model.predict(df) 
        return { "predicted_class" : int (pred[ 0 ])}