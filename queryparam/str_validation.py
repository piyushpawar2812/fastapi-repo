from fastapi import FastAPI,Query
from typing import Annotated

app=FastAPI()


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
    }
    ]

#serch by none validation
# @app.get("/product")
# async def get_prod( search:str | None=None ):
#     if search:
#         search_prod=search.lower()
#         filter_prod=[]
#         for product in PRODUCT:
#             if search_prod in product["title"].lower():
#                 filter_prod.append(product)
#         return filter_prod
#     return PRODUCT

#     


#with lenght search with Annotate
# @app.get("/product")
# async def get_prod( search: Annotated[str,Query(max_length=4)]=None ):
#     if search:
#         search_prod=search.lower()
#         filter_prod=[]
#         for product in PRODUCT:
#             if search_prod in product["title"].lower():
#                 filter_prod.append(product)
#         return filter_prod
#     return PRODUCT

#search with required Annotate validation
# @app.get("/product")
# async def get_prod( search: Annotated[str,Query(min_length=4)]):
#     if search:
#         search_prod=search.lower()
#         filter_prod=[]
#         for product in PRODUCT:
#             if search_prod in product["title"].lower():
#                 filter_prod.append(product)
#         return filter_prod
#     return PRODUCT

#with regular expression
@app.get("/product")
async def get_prod( search: Annotated[str|None,Query(min_length=4, pattern="^[a-z]+$")]=None):
    if search:
        search_prod=search.lower()
        filter_prod=[]
        for product in PRODUCT:
            if search_prod in product["title"].lower():
                filter_prod.append(product)
        return filter_prod
    return PRODUCT