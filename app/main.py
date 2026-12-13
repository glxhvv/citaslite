from fastapi import FastAPI, HTTPException

app = FastAPI()

@app.get("/health")
async def salud():
    return{"Message": "Server ok"}


