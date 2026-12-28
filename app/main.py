from fastapi import Depends, FastAPI, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import User
from app.schemas import Message, UserList, UserPublicSchema, UserSchema

app = FastAPI()


@app.get("/", response_model=Message, status_code=status.HTTP_200_OK)
def read_root():
    return{"message": "Hello, World!"}


@app.post("/register", response_model=UserPublicSchema, status_code=status.HTTP_201_CREATED)
def create_user(user: UserSchema, db: Session = Depends(get_db)):

    new_user = User(username=user.username, email=user.email, password=user.password)

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


@app.get("/users/", response_model=UserList, status_code=status.HTTP_200_OK)
def list_users(db: Session = Depends(get_db)):
    return UserList(users=db.query(User).all())