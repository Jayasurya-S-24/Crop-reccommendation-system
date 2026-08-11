from ..extensions import db
from ..models.user import User


def create_user(name, email, password):
    email = email.strip().lower()
    if User.query.filter_by(email=email).first():
        raise ValueError("An account with this email already exists.")

    user = User()
    user.name = name.strip()
    user.email = email
    user.set_password(password)
    db.session.add(user)
    db.session.commit()
    return user


def authenticate_user(email, password):
    user = User.query.filter_by(email=email.strip().lower()).first()
    if not user or not user.check_password(password):
        return None
    return user