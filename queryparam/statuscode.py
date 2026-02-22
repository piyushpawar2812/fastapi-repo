from fastapi import FastAPI
from fastapi import status

app=FastAPI()

@app.post("/product",status_code=status.HTTP_201_CREATED)
async def create_prod(new_product:str):
    return{"product":new_product,}
    