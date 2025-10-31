from flask import request, jsonify
from app.models.user_model import StoreOwner, StoreOwnerModel
from app.utils.validators import is_valid_email, check_required_fields
from app.utils.jwt_handler import generate_token
from werkzeug.security import check_password_hash

def signup():
    data = request.get_json()
    if not data:
        return jsonify({"message": "No input data provided"}), 400

    required_fields = ["name", "email", "password", "licensenumber"]
    missing_fields = check_required_fields(data, required_fields)
    if missing_fields:
        return jsonify({"message": f"Missing required fields: {', '.join(missing_fields)}"}), 400

    name = data.get("name")
    email = data.get("email")
    password = data.get("password")
    licensenumber = data.get("licensenumber")

    if not is_valid_email(email):
        return jsonify({"message": "Invalid email address"}), 400

    if StoreOwnerModel.find_by_email(email):
        return jsonify({"message": "Email already registered"}), 400

    new_owner = StoreOwner(
        name=name,
        email=email,
        password=password,
        licensenumber=licensenumber
    )
    StoreOwnerModel.save(new_owner)

    return jsonify({"message": "Store owner registered successfully"}), 201

def login():
    data = request.get_json()
    if not data:
        return jsonify({"message": "No input data provided"}), 400

    required_fields = ["email", "password"]
    missing_fields = check_required_fields(data, required_fields)
    if missing_fields:
        return jsonify({"message": f"Missing required fields: {', '.join(missing_fields)}"}), 400

    email = data.get("email")
    password = data.get("password")

    owner_data = StoreOwnerModel.find_by_email(email)
    if not owner_data or not check_password_hash(owner_data["password_hash"], password):
        return jsonify({"message": "Invalid email or password"}), 401

    token = generate_token(owner_data["id"])
    return jsonify({"token": token}), 200