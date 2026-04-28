from fastapi import FastAPI,Request
from mockdata import products

app=FastAPI()

@app.get("/")
def home():
    return "welcome to FastAPI !"

@app.get("/contact")
def contact():
   return  " You can connect with u s any time "
#contact and home are routers

@app.get("/products")
def get_products():
    return products

#path params
@app.get("/products/{product_id}")
def get_one_product(product_id:int):
   ##if product available with id return product, else return error msg
    for oneproduct in products:
        if oneproduct.get("id")==product_id:
            return oneproduct
    return {
       "error":"product not found for this id"
    }
    
#query parameters
@app.get("/greet")
def greet_user(name:str,age:int):
    return{
        "greet":f"hello {name},Hows You ?,Your age is {age}"
    }
#for n numbers of query parameters
@app.get("/greet")
def greet_user(request:Request):
    query_params=dict(request.query_params)
    return {
    "greet":f"Hello {query_params.get('name')},your age is {query_params.get('age')}"
}