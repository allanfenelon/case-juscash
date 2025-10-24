from fastapi import FastAPI
from src.api.analyze_processes_router import process_router
from src.api.health_router import health_router

app = FastAPI(title="JusCash API")

app.include_router(process_router)
app.include_router(health_router)

@app.get("/")
async def root():
    return {"message": "API JusCash funcionando!"}
