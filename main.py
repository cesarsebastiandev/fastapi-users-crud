from uuid import uuid4, UUID
from fastapi import FastAPI, HTTPException
from typing import List
from models import User, Gender, Role, UserUpdateRequest

app = FastAPI()

db: List[User] = [
    User(
        #id = uuid4(),
        id = UUID("70fa5d85-4824-45de-ba98-3264bf485bef"),
        first_name = "SEBASTIAN",
        last_name = "ATM",
        nickname = "cesarsebastiandev",
        gender = Gender.male,
        roles = [Role.superadmin, Role.admin]

    ),
    User(
        # id = uuid4(),
        id=UUID("70fa5d85-4824-45de-ba98-3264bf485bea"),
        first_name="CESAR",
        last_name="ATM",
        nickname="cesarsebastiandev",
        gender=Gender.male,
        roles=[Role.superadmin, Role.admin]

    ),
    User(
        # id = uuid4(),
        id=UUID("70fa5d85-4824-45de-ba98-3264bf485beb"),
        first_name="ANTONIO",
        last_name="ATM",
        nickname="cesarsebastiandev",
        gender=Gender.male,
        roles=[Role.superadmin, Role.admin]

    )
]


@app.get("/api/v1/healthy")
async def root():
    return {"message": "Server is working good..."}

@app.get("/api/v1/users")
async def get_users():
    return db

@app.post("/api/v1/users")
async def create_user(user: User):
    db.append(user)
    return {"message": "User has been created."}

@app.get("/api/v1/users/{user_id}")
async def get_user_by_id(user_id: UUID):
    for user in db:
        if user.id == user_id:
            return user
    raise HTTPException(status_code=404, detail="User not found.")

@app.delete("/api/v1/users/{user_id}")
async def delete_user_by_id(user_id: UUID):
    for user in db:
        if user.id == user_id:
            db.remove(user)
            return {"message": "User has been deleted."}
    raise HTTPException(status_code=404, detail="User not found.")

@app.patch("/api/v1/users/{user_id}")
async def edit_user_by_id(user_update: UserUpdateRequest, user_id: UUID):
    for user in db:
        if user.id == user_id:
            if user_update.first_name is not None:
                user.first_name = user_update.first_name
            if user_update.last_name is not None:
                user.last_name = user_update.last_name
            if user_update.nickname is not None:
                user.nickname = user_update.nickname
            if user_update.roles is not None:
                user.roles = user_update.roles
            return {"message": "User has been updated."}
    raise HTTPException(status_code=404, detail="User not found.")













