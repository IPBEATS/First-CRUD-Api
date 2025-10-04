from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI()


class UserUpdate(BaseModel):
    name: str
    age: int = Field(..., gt=0)


class User(BaseModel):
    id: int
    name: str
    age: int


users = [
    User(id=1, name="Алексей", age=25),
    User(id=2, name="Мария", age=30),
    User(id=3, name="Иван", age=22),
    User(id=4, name="Елена", age=28),
    User(id=5, name="Дмитрий", age=35),
]


@app.put("/users/{user_id}")
async def func(user_id: int, info: UserUpdate) -> User:
    for i in range(1, len(users) + 1):
        if users[i].id == user_id:
            users[i] == User(id=user_id, name=UserUpdate.name, age=UserUpdate.age)
            return users[i]
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
