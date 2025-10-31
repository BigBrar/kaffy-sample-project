from functools import wraps
from flask import request, jsonify
from app.utils.jwt_handler import decode_token
from app.models.user_model import StoreOwnerModel

def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        if "Authorization" in request.headers:
            token = request.headers["Authorization"].split(" ")[1]

        if not token:
            return jsonify({"message": "Token is missing!"}), 401

        try:
            user_id = decode_token(token)
            if isinstance(user_id, str) and ("Token expired" in user_id or "Invalid token" in user_id):
                return jsonify({"message": user_id}), 401
            
            # Find the user in the store_owners.json
            owners = StoreOwnerModel.get_all()
            current_user = next((owner for owner in owners if owner["id"] == user_id), None)

            if current_user is None:
                return jsonify({"message": "User not found!"}), 401

        except Exception as e:
            return jsonify({"message": "Token is invalid!"}), 401

        return f(current_user, *args, **kwargs)

    return decorated
