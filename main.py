from fastapi import FastAPI

app=FastAPI()

@app.get("/")
def home():
    return "welcome to FastAPI !"

@app.get("/contact")
def contact():
   return  " You can connect with u s any time "
#contact and home are routers