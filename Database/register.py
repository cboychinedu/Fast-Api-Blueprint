# Importing the necessary modules 

class RegisterDB: 
    def __init__(self): 
        self.collection = self.db["users"]

    async def register_user(self, user_data: dict): 
        """ Registers a new user in the database. """
        return await self.collection.insert_one(user_data)

    async def user_exists(self, email: str): 
        """ Checks if a user already exists with the given email. """
        return await self.collection.find_one({"email": email}) is not None
