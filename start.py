from fastapi import FastAPI

app=FastAPI()

@app.get("/")
def root_message():
    return{"message":"hello fastAPI"}

@app.post("/greet")
def root_kiya(name:str):
    return{"hello", + name, "how are you"}
    