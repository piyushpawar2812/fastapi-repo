from fastapi import FastAPI
from enum import Enum

app=FastAPI()

class ProductCategory(str,Enum):
    books="books"
    cloth="clothing"
    electronics="electronic"
    
@app.get("/product/{category}")
async def get_product(category:ProductCategory):
    if category==ProductCategory.books:
        return {"response":"Here the list of Category","category":category}
    else:
        return{"meesage":"category does not exist","category":category}
    

@app.get("/product")
async def all_products():
    return {"response":"list of all products"}

@app.get("/product/{product_id}")
async def all_products(product_id):
    return {"response":"Single data fetch","product":product_id}


@app.post("/product")
async def create_product(new_product:str):
    return {"response":"Single data fetch","New product":new_product}

@app.put("/product/{product_id}")
async def update_product(new_update_product:str,product_id:int):
    return {"response":"Single data update","New product":new_update_product,"data updated":product_id}

@app.patch("/product/{product_id}")
async def partial_product(new_modify_product:str,product_id:int):
    return {"response":"Single data update","New product":new_modify_product,"data updated":product_id}


@app.delete("/product/{product_id}")
async def delete_product(product_id:int):
    return {"response":"data deleted data update","data delete":product_id}



@app.get("/product/{category}")
async def all_products(category:str):
    return {"response":"Single Product category","product":category}