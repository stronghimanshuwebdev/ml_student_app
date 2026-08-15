from pymongo import MongoClient
from pymongo.server_api import ServerApi
from urllib.parse import quote_plus

username = "chaturvedihimanshu120_db_user"
password = quote_plus("mongo@123")

uri = f"mongodb+srv://{username}:{password}@cluster0.wvystbi.mongodb.net/?appName=Cluster0"

client = MongoClient(uri, server_api=ServerApi("1"))

try:
    client.admin.command("ping")
    print("Pinged your deployment. You successfully connected to MongoDB!")

except Exception as e:
    print(e)