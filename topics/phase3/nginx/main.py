from fastapi import FastAPI
from app.users.route import  user_router
from app.product.route import product_router
app = FastAPI()
app.include_router(user_router)
app.include_router(product_router)