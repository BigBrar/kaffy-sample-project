from flask import Blueprint, request, jsonify
from app.controllers import auth_controller

# Blueprint for authentication-related routes
auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")


@auth_bp.route("/signup", methods=["POST"])
def signup():
    return auth_controller.signup()


@auth_bp.route("/login", methods=["POST"])
def login():
    return auth_controller.login()
