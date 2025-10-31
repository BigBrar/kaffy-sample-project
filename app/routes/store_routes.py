from flask import Blueprint
from app.controllers import store_controller
from app.utils.decorators import token_required

store_bp = Blueprint("store", __name__, url_prefix="/api/stores")

@store_bp.route("/", methods=["GET"])
@token_required
def get_all_stores(current_user):
    """Get all stores for the logged-in owner."""
    return store_controller.get_all_stores(current_user)

@store_bp.route("/<string:store_id>", methods=["GET"])
@token_required
def get_store(current_user, store_id):
    """Get a specific store by its ID."""
    return store_controller.get_store(current_user, store_id)

@store_bp.route("/", methods=["POST"])
@token_required
def create_store(current_user):
    """Create a new store."""
    return store_controller.create_store(current_user)

@store_bp.route("/<string:store_id>", methods=["PUT"])
@token_required
def update_store(current_user, store_id):
    """Update an existing store."""
    return store_controller.update_store(current_user, store_id)

@store_bp.route("/<string:store_id>", methods=["DELETE"])
@token_required
def delete_store(current_user, store_id):
    """Delete a store."""
    return store_controller.delete_store(current_user, store_id)