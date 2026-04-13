# Importing the necessary modules 
from fastapi import APIRouter

# Creating the router class 
home = APIRouter() 

# Creating the get route for the home page 
@home.get("/")
def homePage(): 
    return { "message": "Welcome to the Home page."}