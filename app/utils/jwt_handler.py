import jwt
import datetime
from flask import current_app

def generate_token(user_id):
    """
    Generates a JWT token for a given user ID.
    """
    try:
        payload = {
            "exp": datetime.datetime.utcnow() + datetime.timedelta(days=1),
            "iat": datetime.datetime.utcnow(),
            "sub": user_id
        }
        return jwt.encode(
            payload,
            current_app.config.get("SECRET_KEY"),
            algorithm="HS256"
        )
    except Exception as e:
        return e

def decode_token(token):
    """
    Decodes a JWT token.
    """
    try:
        payload = jwt.decode(token, current_app.config.get("SECRET_KEY"), algorithms=["HS256"])
        return payload["sub"]
    except jwt.ExpiredSignatureError:
        return "Token expired. Please log in again."
    except jwt.InvalidTokenError:
        return "Invalid token. Please log in again."
