# import strawberry
# from fastapi import FastAPI
# from strawberry.fastapi import GraphQLRouter

# @strawberry.type
# class Query:
#     @strawberry.field
#     def hello(self) -> str:
#         return " this is GRAPHQL"


#     @strawberry.field
#     def greet(self, name: str) -> str:
#         return f"Hello {name}"



# schema = strawberry.Schema(query=Query)

# graphql_app = GraphQLRouter(schema)

# app = FastAPI()
# app.include_router(graphql_app, prefix="/graphql")



# import strawberry
# from fastapi import FastAPI
# from strawberry.fastapi import GraphQLRouter
# from typing import List

# # -------------------
# # Data model
# # -------------------
# @strawberry.type
# class Product:
#     id: int
#     name: str
#     price: float


# # Fake database
# products_db = [
#     Product(id=1, name="Laptop", price=75000.0),
#     Product(id=2, name="Mouse", price=1200.0),
#     Product(id=2, name="Keybord", price=125500.0),
#     Product(id=2, name="Screen", price=155500.0),
#     Product(id=2, name="CPU", price=145200.0),
#     Product(id=2, name="Matherbord", price=155200.0),
#     Product(id=2, name="Monitor", price=120555.0),
    
# ]


# # -------------------
# # Query
# # -------------------
# @strawberry.type
# class Query:
#     @strawberry.field
#     def products(self) -> List[Product]:
#         return products_db


# # -------------------
# # Mutation
# # -------------------
# @strawberry.type
# class Mutation:
#     @strawberry.field
#     def add_product(self, name: str, price: float) -> Product:
#         new_product = Product(
#             id=len(products_db) + 1,
#             name=name,
#             price=price
#         )
#         products_db.append(new_product)
#         return new_product


# schema = strawberry.Schema(query=Query, mutation=Mutation)

# graphql_app = GraphQLRouter(schema)

# app = FastAPI()
# app.include_router(graphql_app, prefix="/graphql")



import strawberry
from fastapi import FastAPI
from strawberry.fastapi import GraphQLRouter
from typing import List
from pymongo import MongoClient
from bson import ObjectId
from DBConnection import ConnectionDataBases

# -------------------
# MongoDB Connection
# -------------------
# client = MongoClient("mongodb://localhost:27017")
db = ConnectionDataBases["graphql_db"]
product_collection = product_collection = db["products"]

# -------------------
# GraphQL Type
# -------------------
@strawberry.type
class Product:
    id: str
    name: str
    price: float


# -------------------
# Query
# -------------------
@strawberry.type
class Query:
    @strawberry.field
    def products(self) -> List[Product]:
        products = []
        for item in product_collection.find():
            products.append(
                Product(
                    id=str(item["_id"]),
                    name=item["name"],
                    price=item["price"]
                )
            )
        return products


# -------------------
# Mutation
# -------------------
@strawberry.type
class Mutation:
    @strawberry.field
    def add_product(self, name: str, price: float) -> Product:
        result = product_collection.insert_one({
            "name": name,
            "price": price
        })

        return Product(
            id=str(result.inserted_id),
            name=name,
            price=price
        )


schema = strawberry.Schema(query=Query, mutation=Mutation)

graphql_app = GraphQLRouter(schema)

app = FastAPI()
app.include_router(graphql_app, prefix="/graphql")
