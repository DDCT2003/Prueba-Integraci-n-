from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import csv, logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
logger = logging.getLogger("ecologistics")

class Envio(BaseModel):
    id: str = Field(..., description="Id de envío")
    cliente: str
    direccion: str
    estado: str

envios_db: dict[str, Envio] = {}

def cargar_csv_a_memoria(ruta_csv: str):
    with open(ruta_csv, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        registros = 0
        for row in reader:
            e = Envio(
                id=row["id_envio"],
                cliente=row["cliente"],
                direccion=row["direccion"],
                estado=row["estado"],
            )
            envios_db[e.id] = e
            registros += 1
    logger.info(f"Archivo cargado con {registros} registros.")
    logger.info("Datos transformados a formato JSON.")

app = FastAPI(title="EcoLogistics API", version="1.0.0")

@app.on_event("startup")
def startup_event():
    cargar_csv_a_memoria("envios.csv")
    logger.info("API iniciada en puerto 8080 (uvicorn).")

@app.get("/envios", response_model=list[Envio], summary="Listar envíos")
def listar_envios():
    return list(envios_db.values())

@app.get("/envios/{id}", response_model=Envio, summary="Obtener envío por id")
def obtener_envio(id: str):
    if id not in envios_db:
        raise HTTPException(status_code=404, detail="Envío no encontrado")
    return envios_db[id]

@app.post("/envios", response_model=Envio, summary="Registrar nuevo envío", status_code=201)
def crear_envio(envio: Envio):
    if envio.id in envios_db:
        raise HTTPException(status_code=409, detail="El id ya existe")
    envios_db[envio.id] = envio
    return envio
