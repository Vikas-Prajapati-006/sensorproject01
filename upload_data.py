from pymongo.mongo_client import MongoClient
import pandas as pd
import json
import os
from dotenv import load_dotenv

load_dotenv()

#url
uri=os.getenv("MONGO_DB_URL")

#create a new client and connect to server
client=MongoClient(uri)

#create database name and collection name
DATABASE_NAME="Sensor"
COLLECTION_NAME="waferfault"

df=pd.read_csv("notebooks/wafer_23012020_041211.csv")


df=df.drop("Unnamed: 0",axis=1)

json_record=list(json.loads(df.T.to_json()).values())

client[DATABASE_NAME][COLLECTION_NAME].insert_many(json_record)