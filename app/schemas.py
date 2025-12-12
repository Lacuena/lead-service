from sqlalchemy import Colum, Integer, String, Text
from app.db import Base 

class LeadORM(Base):
    __tablename__= "leads"

    id = Column(Integer, primary_key=True,index=True)
    name = Column(String,nullable=False)
    email = Column(String, nullable=False)
    phone = Column(String, nullable=False)
    restaurant_type = Column(String, nullable=False)
    City = Column(String, nullable=False)
    
    # Agregue este cambio para guardar la informacion enriquecida 
    extra_info = Column(Text, nullable=True)
