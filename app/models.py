from pydantic import BaseModel,EmailStr

class LeadCreate(BaseModel):
    name : str
    email : EmailStr
    phone : str 
    restaurant_type : str
    city : str

class leadResponse(LeadCreate):
    id : int 

# Modifique desde aqui 

class LeadSearch(BaseModel):
    query: str
    