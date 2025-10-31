from flask import Blueprint

# Import all blueprints
from .auth_routes import auth_bp
from .medicine_routes import medicine_bp
from .store_routes import store_bp
from .user_routes import user_bp

# You can also create a list of blueprints to register in your app factory
all_blueprints = [
    auth_bp,
    medicine_bp,
    store_bp,
    user_bp,
]
