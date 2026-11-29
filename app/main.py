from fastapi import FastAPI, HTTPException

app = FastAPI()

@app.get("/")
async def salud():
    return{"Message": "Server ok"}


@app.get("/items/{item_id}")
async def read_item(item_id: int):
    return {"item_id": item_id}