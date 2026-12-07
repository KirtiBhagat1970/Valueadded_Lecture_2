from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

class CalculatorInput(BaseModel):
    num1:int
    num2:int
    
@app.post("/add")
def addition(data:CalculatorInput):
    return{
        "result":data.num1+data.num2
    }


@app.post("/sub")
def substraction(num1:int,num2:int):
    return{
        "result":num1-num2
    }

@app.post("/mul")   
def multiplication(num1:int,num2:int):
    return{
        "result":num1*num2
    }

# @app.post("/div")
# def division(num1:int,num2:int):
#     try:
#         return{
#         "result":num1/num2
        
#         }
#     except ZeroDivisionError():
#         print("number cannot divide by zero")