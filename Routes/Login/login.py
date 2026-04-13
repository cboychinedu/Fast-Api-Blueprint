# Importing the necessary modules 
from fastapi import APIRouter

# Creating the router class 
login = APIRouter()

# Creating the post route 
@login.post("/")
def loginUser(): 
    return { "message": "Login Successful" }


# Creating the get route 
@login.get("/")
def loginUser(): 
    return { "message": "Get Route for the login User."}