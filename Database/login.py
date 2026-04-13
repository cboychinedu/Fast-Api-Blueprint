# Importing the necessary modules 

class LoginDB: 
    def __init__(self): 
        self.collection = self.db["users"]

    def authenticate_user(self, credentials: dict): 
        """ Authenticates a user based on credentials (e.g., email and password). """
        return self.collection.find_one(credentials)

    def find_user_by_email(self, email:str): 
        """ Finds a user by their email address. """
        # return await self.collection.find_one({"email": email})
        return { "email": email }
