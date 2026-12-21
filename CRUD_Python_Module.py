from pymongo import MongoClient
from pymongo.errors import PyMongoError


class AnimalShelter(object):
    """CRUD operations for the animals collection in MongoDB."""

    def __init__(self, username, password):
        """Initialize the MongoDB connection."""
        HOST = 'localhost'
        PORT = 27017
        DB = 'aac'
        COL = 'animals'

        # Initialize the authenticated database connection
        self.client = MongoClient(
            host=HOST,
            port=PORT,
            username=username,
            password=password,
            authSource='admin'
        )
        self.database = self.client[DB]
        self.collection = self.database[COL]

    def create(self, data):
        """Insert a document into the animals collection."""

        # Verify that the input is a nonempty dictionary
        if not isinstance(data, dict) or not data:
            return False

        try:
            result = self.collection.insert_one(data)
            return result.acknowledged
        except PyMongoError as error:
            print(f"Error inserting document: {error}")
            return False

    def read(self, query):
        """Return documents matching the specified query."""

        # Verify that the query is a dictionary
        if not isinstance(query, dict):
            return []

        try:
            # Convert the MongoDB cursor into a list
            return list(self.collection.find(query))
        except PyMongoError as error:
            print(f"Error reading documents: {error}")
            return []

    def update(self, query, data):
        """Update documents matching the specified query."""

        # Validate the query and update data
        if not isinstance(query, dict) or not query:
            return 0

        if not isinstance(data, dict) or not data:
            return 0

        try:
            # Update matching documents and return modified count
            result = self.collection.update_many(
                query, {"$set": data}
            )
            return result.modified_count
        except PyMongoError as error:
            print(f"Error updating documents: {error}")
            return 0

    def delete(self, query):
        """Delete documents matching the specified query."""

        # Prevent accidental deletion of the entire collection
        if not isinstance(query, dict) or not query:
            return 0

        try:
            # Delete matching documents and return deleted count
            result = self.collection.delete_many(query)
            return result.deleted_count
        except PyMongoError as error:
            print(f"Error deleting documents: {error}")
            return 0
