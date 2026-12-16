from fastapi import APIRouter, Depends
from app.users.service import UserService
from app.users.repo import UserRepository

user_router = APIRouter()

def get_user_repository():
    return UserRepository()

def get_user_service(repo=Depends(get_user_repository)):
    return UserService(repo)

@user_router.get("/users")
def get_users(service=Depends(get_user_service)):
    return service.get_all_users()

@user_router.get("/users/{user_id}")
def get_user(user_id: int, service=Depends(get_user_service)):
    return service.get_user_by_id(user_id)

@user_router.post("/users")
def create_user(user_data: dict, service=Depends(get_user_service)):
    return service.create_user(user_data)



