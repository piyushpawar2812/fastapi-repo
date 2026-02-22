import uvicorn
from fastapi import FastAPI

app = FastAPI()



PRODUCT = [
    {
        "id": 1,
        "title": "Wireless Noise-Cancelling Headphones",
        "price": 249.99,
        "description": "Premium over-ear headphones with active noise cancellation and 30-hour battery life."
    },
    {
        "id": 2,
        "title": "Mechanical Gaming Keyboard",
        "price": 120.50,
        "description": "RGB backlit mechanical keyboard with tactile blue switches and programmable macro keys."
    },
    {
        "id": 3,
        "title": "Smart Fitness Tracker",
        "price": 59.95,
        "description": "Waterproof wristband that monitors heart rate, sleep patterns, and daily steps."
    },
    {
        "id": 4,
        "title": "4K Ultra HD Action Camera",
        "price": 199.00,
        "description": "Compact waterproof camera capable of 4K video recording with 170-degree wide-angle lens."
    },
]

@app.get("/")
async def all_product():
    return PRODUCT


@app.get("/allproduct/{product_id}")
async def a_product(product_id: int):
    for product in PRODUCT:
        if product["id"] == product_id:
            return product
        
@app.post("/addprod")
async def add_product(new_product:dict):
    PRODUCT.append(new_product)
    return {"status":"created","product":new_product}

@app.put("/updateprod/{product_id}")
async def add_product(update_product:dict,product_id:int):
    for index,product in enumerate(PRODUCT):
        if product["id"]==product_id:
            PRODUCT[index]=update_product
            return {"status":"updated","product":update_product,"product id":product_id}


@app.delete("/deleteprod/{product_id}")
async def add_product(product_id:int):
    for index,product in enumerate(PRODUCT):
        if product["id"]==product_id:
            PRODUCT.pop(index)
            return {"status":"Deleted","product id":product_id}