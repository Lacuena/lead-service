from dotenv import load_dotenv
from pathlib import Path
import time 
from sqlalchemy.exc import OperationalError

env_path = Path(__file__).resolve().parent.parent / '.env.example'

#  Cargar la ruta absoluta
load_dotenv(dotenv_path=env_path)

import json      
from typing import List  
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session 

from .models import LeadCreate, LeadResponse, LeadSearch
from .schemas import LeadORM                              
from .db import get_db, Base, engine
from .services.api_client import fetch_city_info          
from .services.vector_service import embed, similarity

app = FastAPI(title="Microservicio de Leads de Restaurantes")

# main.py - Bloque startup_db_init (MODIFICAR)

@app.on_event("startup")
def startup_db_init_diagnostic():

    print("--- INICIANDO DIAGNÓSTICO DE CONEXIÓN ---")
    
    try:
        Base.metadata.create_all(bind=engine)
        print("DIAGNÓSTICO: Tablas creadas con éxito. (El problema estaba en el logging anterior).")
    except OperationalError as e:
        print("DIAGNÓSTICO: Falló la conexión/creación de tablas.")
        raise
    except Exception as e:
        print(f"DIAGNÓSTICO: Error inesperado: {e}")
        raise


@app.post("/api/leads", response_model=LeadResponse)
async def create_lead(lead: LeadCreate, db: Session = Depends(get_db)):

    # Llamar API externa ( basado en la ciudad)
    external_info = await fetch_city_info(lead.city)

    db_lead = LeadORM(
        name = lead.name,
        email = lead.email,
        phone = lead.phone,
        restaurant_type = lead.restaurant_type,
        city = lead.city,
        extra_info = json.dumps(external_info)
        
    )



    db.add(db_lead)      
    db.commit()     

    # Obtener el ID generado por la DB
    db.refresh(db_lead) 

    # Devolver el lead guardado 
    return db_lead



@app.get("/api/leads", response_model=List[LeadResponse]) 
def list_leads(db: Session = Depends(get_db)):

    # Recupera todos los leads de la tabla "leads".
    leads = db.query(LeadORM).all()
    
    return leads


@app.post("/api/leads/search", response_model=List[LeadResponse])
def search_leads(search_body: LeadSearch, db: Session = Depends(get_db)):

    
    #  Obtener el "vector" de la consulta del usuario
    search_vector = embed(search_body.query) 
    
    # Obtener todos los leads de la DB
    all_leads = db.query(LeadORM).all()
    
    # 3. Calcular la similitud para cada lead
    scored_leads = []
    for lead in all_leads:
        lead_vector = embed(lead.name) 
        
        # Calcular la similitud (comparando las longitudes de texto)
        sim_score = similarity(search_vector, lead_vector)
        
        scored_leads.append({
            "lead": lead,
            "score": sim_score
        })
        
    sorted_leads = sorted(
        [item for item in scored_leads if item["score"] > 0.0], 
        key=lambda x: x["score"], 
        reverse=True
    )
    
    return [item["lead"] for item in sorted_leads]

@app.get("/health")
def health_check():
    return {"status": "ok"}



