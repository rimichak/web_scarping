from pymongo import MongoClient
from models.scraped_data import ScrapedData

client = MongoClient("mongodb://localhost:27017/")
db = client["my_database"]
collection = db["my_collection"]

def insert_data(data: ScrapedData):
    try:
        collection.insert_one(data.dict())
        print("Data inserted into MongoDB successfully!")
    except Exception as e:
        print(f"Error inserting data: {e}")
        
def get_data(query):
    return collection.find(query)