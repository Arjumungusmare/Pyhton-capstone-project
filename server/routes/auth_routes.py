
from fastapi import APIRouter, HTTPException, Depends

from app.database import get_db_connection
from schemas.auth_schema import SignupSchema, LoginSchema
from utils.security import (
    hash_password,
    verify_password,
    create_access_token
)
from app.dependencies import get_current_user

router = APIRouter()


@router.post("/signup")
def signup(user: SignupSchema):

    if user.password != user.confirm_password:
        raise HTTPException(
            status_code=400,
            detail="Passwords do not match"
        )

    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "SELECT id FROM users WHERE email = %s",
            (user.email,)
        )

        existing_user = cursor.fetchone()

        if existing_user:
            raise HTTPException(
                status_code=400,
                detail="Email already registered"
            )

        hashed_password = hash_password(user.password)

        cursor.execute(
            """
            INSERT INTO users
            (name, email, password_hash, role)
            VALUES (%s, %s, %s, %s)
            RETURNING id
            """,
            (
                user.name,
                user.email,
                hashed_password,
                "member"
            )
        )

        new_user = cursor.fetchone()
        conn.commit()

        return {
            "message": "Signup successful!",
            "user_id": new_user[0],
            "name": user.name,
            "email": user.email
        }

    except HTTPException:
        conn.rollback()
        raise

    except Exception as error:
        conn.rollback()
        print("Signup error:", error)
        raise HTTPException(
            status_code=500,
            detail="Signup failed"
        )

    finally:
        cursor.close()
        conn.close()


@router.post("/login")
def login(user: LoginSchema):

    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            """
            SELECT id, name, email, password_hash
            FROM users
            WHERE email = %s
            """,
            (user.email,)
        )

        existing_user = cursor.fetchone()

    finally:
        cursor.close()
        conn.close()

    if existing_user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    if not verify_password(
        user.password,
        existing_user[3]
    ):
        raise HTTPException(
            status_code=401,
            detail="Incorrect password"
        )

    access_token = create_access_token(
        {"sub": str(existing_user[0])}
    )

    return {
        "message": "Login successful",
        "user_id": existing_user[0],
        "name": existing_user[1],
        "email": existing_user[2],
        "access_token": access_token,
        "token_type": "bearer"
    }


@router.get("/profile")
def profile(
    current_user: str = Depends(get_current_user)
):

    return {
        "message": "You are authenticated",
        "user_id": current_user
    }
