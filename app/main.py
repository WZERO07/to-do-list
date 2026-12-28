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


# add a PUT endpoint where a user can update their username and email, but not their password. The endpoint should take a user ID as a path parameter and the new username and email in the request body. It should return the updated user information.
# the user should be able to update their data if logged in.
#build later after login functionality is implemented.
#after implementing the update functionality, add a test for it in the test_app.py file. The test should create a user, update their username and email, and then check that the updated information is returned correctly.


@app.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        return {"message": "User not found"}
    db.delete(user)
    db.commit()
    return {"message": "User deleted successfully"}