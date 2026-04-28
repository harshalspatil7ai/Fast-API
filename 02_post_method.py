from fastapi import FastAPI,Request
from mockdata import products
from dtos import ProductDTO
app=FastAPI()

@app.post("/create_product")
def create_product(product_data:ProductDTO):
    product_data=product_data.model_dump()
    products.append(product_data) 
    return {"status":"Product Created Successfully..","data":products}

#put and delete method

@app.put("/update_product/{product_id}")
def update_product(product_data:ProductDTO,product_id:int):
    for index, oneProduct in enumerate(products):
        if oneProduct.get("id")==product_id:
            products[index]=product_data.model_dump()
            return {"status":"product updated successfully",'product':product_data}

    return {"error":"product not found for this id"
            
        }
@app.delete("/deleted_product/{product_id}")
def deleted_product(product_id:int):
    for index,oneProduct in enumerate(products):
        deleted_product=products.pop(index)
        return {"status":"producte deleted successfully ","product":deleted_product}
    
    return {"error":"product not found for this id"
            
        }
        