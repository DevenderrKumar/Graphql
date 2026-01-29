import strawberry
from fastapi import FastAPI
from strawberry.fastapi import GraphQLRouter
from typing import List
from pymongo import MongoClient
from bson import ObjectId



def ConnectionDataBases():
    client = MongoClient("mongodb://localhost:27017")
    # db = client["graphql_db"]
    # product_collection = db["products"]
    return client