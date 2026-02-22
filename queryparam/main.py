from fastapi import FastAPI

app=FastAPI()

@app.get("/product")
async def all_product(category:str):
    return {"status":"ok","product": category} #http://127.0.0.1:1111/product?category=books

@app.get("/stuff")
async def all_stuff(category:str,limit:int):
    return {"status":"ok","STuuf": category,"limit stuff":limit} #http://127.0.0.1:1111/stuff?category=book&limit=2
