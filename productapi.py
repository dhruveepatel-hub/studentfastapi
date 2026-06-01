from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

pro = []

class products(BaseModel):
    id:int
    name:str
    description:str
    price:int

@app.post("/postproducts/")
def create_product(product:products):
    pro.append(product.dict())
    return{
        "msg":"product added successfully",
        "data": pro
    }

@app.get("/getproducts/")
def get_product():
    return{
        "msg":"product recieved successfully",
        "data":pro
    }
