from fastapi import APIRouter

product_router = APIRouter()

@product_router.get("/products")
def get_all_products():
    return [{"id": 1, "name": "Product A"}, {"id": 2, "name": "Product B"}]