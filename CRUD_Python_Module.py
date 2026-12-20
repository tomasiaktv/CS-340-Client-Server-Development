# Example Python Code to Insert a Document 

from pymongo import MongoClient
from pymongo.errors import PyMongoError
from urllib.parse import quote_plus

class AnimalShelter(object): 
    """ CRUD operations for Animal collection in MongoDB """ 

    def __init__(self, username, password): 
        
        HOST = 'localhost'
        PORT = 27017
        DB = 'aac'
        COL = 'animals'
        # 
        # Initialize Connection 
        # 
        connection = (f"mongodb://{quote_plus(username)}:{quote_plus(password)}"
                      f"@{HOST}:{PORT}/?authSource=admin")
        
        self.client = MongoClient(connection)
        self.database = self.client[DB]
        self.collection = self.database[COL]

    def create(self, data):
        """Insert a document. Return True on success, False otherwise."""
        if not isinstance(data, dict) or not data:
            return False

        try:
            result = self.collection.insert_one(data)
            return result.acknowledged
        except PyMongoError as error:
            print(f"Create error: {error}")
            return False

    def read(self, query):
        """Return matching documents as a list, or [] on failure."""
        if not isinstance(query, dict):
            return []

        try:
            cursor = self.collection.find(query)
            return list(cursor)
        except PyMongoError as error:
            print(f"Read error: {error}")
            return []
    
    
    def update(self, query, new_values):
        """Update the matched documents and return the number modified."""
        if not isinstance(query, dict) or not isinstance(new_values, dict):
            return 0

        if not query or not new_values:
            return 0

        try:
            # Update all documents matching the query.
            result = self.collection.update_many(
                query,
                {"$set": new_values}
            )
            return result.modified_count

        except PyMongoError as error:
            print(f"Update error: {error}")
            return 0

    def delete(self, query):
        """Delete the matched documents and return the number removed."""
        if not isinstance(query, dict) or not query:
            return 0

        try:
            # Remove all documents matching the query.
            result = self.collection.delete_many(query)
            return result.deleted_count

        except PyMongoError as error:
            print(f"Delete error: {error}")
            return 0