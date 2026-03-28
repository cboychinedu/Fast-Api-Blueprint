# Importing the necessary modules 
from fastapi import APIRouter 

# Creating the route class 
register = APIRouter() 

# Creating the get route 
@register.get("/")
def registerUser(): 
    return { "message": "User registered" }