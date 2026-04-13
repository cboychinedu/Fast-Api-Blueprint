# Importing the necessary modules 
import os
from fastapi import APIRouter, Request
from MachineLearning.machineLearning import MachineLearning

# Creating the route class 
register = APIRouter() 

# Creating an instance of the machine learning class 
ml = MachineLearning() 

# Creating the get route 
@register.get("/")
def registerUser(): 
    return { "message": "User registered" }

# Creating the post route for the register page 
@register.post("/")
async def registerUser(request: Request): 
    # Getting the user's request body 
    userData = await request.json()
    
    # Checking the env 
    secretKey = os.getenv("SECRET_KEY")
    
    # Executing the ml class 
    ml.printModelPath()
    
    # Displaying the user's data 
    print(secretKey); 
    
    # Sending back the user's data 
    return userData