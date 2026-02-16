from fastapi import FastAPI , HTTPException
from pydantic import BaseModel, EmailStr , Field
from typing import List,Dict

app=FastAPI()

resumes:Dict[int,dict]={}
current_id=1

class Resume(BaseModel):
    name: str=Field(...,min_length=2)
    email:EmailStr
    phone:str | None=None
    skills:List[str]=Field(...,min_length=1)
    
    experience_years: int=Field(...,ge=0)

@app.get('/health')
def health_check():
    return {'status':'ok'}

@app.post('/resumes',status_code=201)
def create_resume(resume:Resume):
    global current_id
    resumes[current_id]=resume.dict()

    response={
        'id': current_id,
        'msg':'Resume Submited Successfully'
    }

    current_id+=1
    return response

@app.get('/resume/{resume_id}')
def get_resume(resume_id:int):
    if resume_id not in resumes:
        raise HTTPException(status_code=404,detail='Resume not Found')
    return resumes[resume_id]

@app.get('/resumes')
def get_all_resumes():
    return resumes
