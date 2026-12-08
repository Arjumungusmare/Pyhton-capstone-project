from sqlalchemy.orm import Session
from server.models.kudos import Kudos
from server.models.user import User
from server.app.database import get_db

def get_wall_kudos(session: Session):
    return session.query(Kudos).all()
   