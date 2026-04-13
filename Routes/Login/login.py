# Importing the necessary modules 
from fastapi import APIRouter
from Database.connect import DatabaseRoot

# 
db = DatabaseRoot()

# Creating the router class 
login = APIRouter()

# Creating the post route 
@login.post("/")
def loginUser(): 
    emailValue = db.find_user_by_email(email="cmbonu@ymail.com")
    print(emailValue)
    # return { "message": "Login Successful" }
    return emailValue


# Creating the get route 
@login.get("/")
def loginUser(): 
    return { "message": "Get Route for the login User."}