import httpx 
import os 
import sys 

API_KEY = os.getenv("EXTERNAL_API_KEY","")
BASE_URL = os.getenv("EXTERNAL_API_URL")

# Validación si las variables no están definidas 
if not API_KEY or not BASE_URL:
    print("ERROR: Las variables EXTERNAL_API_KEY y EXTERNAL_API_URL deben estar definidas en el entorno.")
    sys.exit(1)


async def fetch_city_info(city: str):
    params = {"city": city}
    headers = {"X-Api-Key": API_KEY}


    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(BASE_URL, params=params, headers=headers, timeout=10)
            response.raise_for_status()
            return response.json()
        except Exception:
           # En caso de un error externo, regresamos algo sencillo 
           return {"error": "no_external_data"}
        