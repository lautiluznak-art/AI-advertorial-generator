Markdown# AI Article Generator - Backend & AI Orchestration Pipeline

This project is an AI-driven backend tool designed to process deep product research and generate structured, high-converting listicle/advertorial outlines automatically, fulfilling the core requirements of the technical assessment.

## 📹 Video Walkthrough (Loom)
* https://www.loom.com/share/edd7e46367d046da91b47aceebf7f665

## 🛠️ Tech Stack & Architecture
- **Framework:** FastAPI (Python 3.11+)
- **LLM Orchestration:** Google GenAI SDK (`google-genai`)
- **Model:** `gemini-2.0-flash`
- **Environment Management:** `python-dotenv`
- **Server:** Uvicorn

## 🚀 Quick Start & Installation

### 1. Prerequisites
Ensure you have Python 3.11+ installed.

### 2. Environment Setup
Create a `.env` file in the root directory with your Gemini API Key:
```env
GEMINI_API_KEY=your_gemini_api_key_here
3. Install DependenciesBashpip install fastapi uvicorn google-genai python-dotenv
4. Run the ServerStart the FastAPI server with a single command:  Bashuvicorn main:app --reload --port 8001
The API will be available at http://localhost:8001.Interactive Swagger API documentation can be accessed at http://localhost:8001/docs.📡 API Endpoint UsagePOST /api/upload-researchAccepts product research data and outputs a structured article outline in JSON format.Sample Input Payload:JSON{
  "investigacion": "Curso de automatización con bases de datos y Python.",
  "audiencia": "Desarrolladores y profesionales tech.",
  "objetivo": "Vender inscripciones al curso."
}
Sample Output Response (200 OK):JSON{
  "status": "exito",
  "mensaje": "Estructura del artículo generada con IA",
  "estructura_articulo": {
    "titulos_sugeridos": [
      "Estrategia Comprobada para Optimizar tus Resultados",
      "Cómo Transformar tu Negocio en Simples Pasos",
      "La Guía Definitiva para Escalar tu Proyecto"
    ],
    "secciones": [
      {"orden": 1, "nombre_seccion": "Titular e Introducción", "objetivo": "Captar la atención"},
      {"orden": 2, "nombre_seccion": "Solución", "objetivo": "Presentar el producto"}
    ]
  }
}
