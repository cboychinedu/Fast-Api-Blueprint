# Importing the necessary modules 
import uvicorn
from fastapi import FastAPI
from Logs.logger import LoggingMiddleware
from fastapi.middleware.cors import CORSMiddleware

# Importing the necessary routes 
from Login.login import login
from Register.register import register
from Home.home import home

# Creating an instance of the fast api class 
app = FastAPI(
    docs_url=None,
    redoc_url=None, 
    openapi_url=None
)

# Defining the client origins 
origins = [
    "http://localhost:3000", 
    "http://127.0.0.1:3000",
    "https://your-frontend-domain.com"
]

# Adding the cors configurations 
app.add_middleware(
    CORSMiddleware, 
    allow_origins=origins, 
    allow_credentials=True, 
    allow_methods=["*"], 
    allow_headers=["*"]
)

# Adding the logger 
app.add_middleware(LoggingMiddleware) 

# Including the routers 
app.include_router(home, tags=["Home Route"])
app.include_router(login, prefix="/login", tags=["Authentication"])
app.include_router(register, prefix="/register", tags=["Authentication"])

# Running the main application 
if __name__ == "__main__": 
    uvicorn.run("app:app", host="localhost", port=3001, reload=True)