from fastapi import APIRouter

router = APIRouter(prefix="/products",
                    tags=["products"], 
                    responses={404: {"message": "Not found"}})


products_list = [
        {"id": 1, "name": "Laptop", "price": 999.99},
        {"id": 2, "name": "Smartphone", "price": 499.99},
        {"id": 3, "name": "Headphones", "price": 199.99},
        {"id": 4, "name": "Smartwatch", "price": 299.99}
    ]

@router.get("/")
async def products():
    return products_list

@router.get("/{id}")
async def products(id: int):
    return products_list[id]



#Consultas Thunder Client
#http://127.0.0.1:8000/products/0