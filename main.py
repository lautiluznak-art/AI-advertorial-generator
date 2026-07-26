from fastapi import FastAPI, Body
from parser import extract_marketing_context
from generator import generate_article_outline

app = FastAPI()

@app.get("/")
def home():
    return {
        "mensaje": "Backend funcionando"
    }

@app.post("/api/upload-research")
def upload_research(data: dict = Body(...)):
    # 1. Filtrar los datos con el parser
    contexto_filtrado = extract_marketing_context(data)
    
    # 2. Generar la estructura del artículo usando OpenAI
    estructura_generada = generate_article_outline(contexto_filtrado)
    
    return {
        "status": "exito",
        "mensaje": "Estructura del artículo generada con IA",
        "contexto_filtrado": contexto_filtrado,
        "estructura_articulo": estructura_generada
    }