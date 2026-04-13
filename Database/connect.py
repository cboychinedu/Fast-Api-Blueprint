# Importing the necessary modules 
import os
from .login import LoginDB
from .register import RegisterDB

# Configuration for MongoDB 
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
DATABASE_NAME = os.getenv("DATABASE_NAME", "fast_api_blueprint_db")

# Root class for MongoDB database connection and operations 
class DatabaseRoot(LoginDB, RegisterDB): 
    def __init__(self): 
        # Initializing the client and the database 
        pass 
    #     self.client = MONGO_URI
    #     self.db = self.client[DATABASE_NAME]

    #     # Initializing the login and register database operations 
    #     self.login = LoginDB(self.db)
    #     self.register = RegisterDB(self.db)

    # async def ping_database(self): 
    #     """ Pings the database to ensure a successful connection. """
    #     try: 
    #         await self.db.command("ping")
    #         print("Successfully connected to MongoDB!")
    #         return True 
    #     except Exception as error: 
    #         print(f"Error connecting to MongoDB: {error}")
    #         return False 

# Creating a singleton instance of the DatabaseRoot class 
database = DatabaseRoot() 

