from sqlalchemy.orm import Session
from passlib.hash import bcrypt

from app.models import User, Role


def get_user(db: Session, id: int):
    return db.query(User).filter(User.id == id).first()


def get_user_by_username(db: Session, username: str):
    return db.query(User).filter(User.username == username).first()


def get_role(db: Session, id: int):
    return db.query(Role).filter(Role.id == id).first()


def can_manage(manager_level: int, target_level: int):
    return manager_level < target_level


def create_user(db: Session, creator: User, username: str, password: str, role_id: int):
    role = get_role(db, role_id)
    if not role:
        raise Exception("Invalid role")

    if creator.role.role_level >= role.role_level:
        raise Exception("Not allowed to create this role")

    # bcrypt has 72-byte limit → safe
    hashed = bcrypt.hash(password[:72])

    user = User(
        username=username,
        password_hash=hashed,
        role_id=role_id,
        parent_id=creator.id,
    )

    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def update_username(db: Session, user: User, new_username: str):
    user.username = new_username
    db.commit()
    db.refresh(user)
    return user


def reset_password(db: Session, user: User, new_password: str):
    user.password_hash = bcrypt.hash(new_password[:72])
    db.commit()
    return user


def delete_user(db: Session, user: User):
    db.delete(user)
    db.commit()
