from fastapi import APIRouter
from models import User, db
from sqlalchemy.orm import sessionmaker  

auth_router = APIRouter(prefix="/auth", tags=["auth"])

@auth_router.get("/") #https://127.0.0.1:8000/auth/
def index():
    return {"message": "Auth route behgins here"}

@auth_router.post("/register") #https://127.0.0.1:8000/auth/register
async def register(name:str, email:str, password:str):
    Session = sessionmaker(bind=db)
    session = Session()

    user = session.query(User).filter_by(User.email==email).first()

    if user: # se ja existe um utilizador
        return {"message": "An user with this email already exists."}
    else:
        new_user = User(name,email,password)
        session.add(new_user)
        session.commit()
        return {"message": "User registered with success" }

    
       
    
    

