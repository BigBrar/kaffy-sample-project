from flask import Blueprint, request, jsonify
from app.controllers import user_controller

# Blueprint for user-facing routes
user_bp = Blueprint("users", __name__, url_prefix="/api/users")


@user_bp.route("/search_medicine", methods=["GET"])
def search_medicine():
    """
    Allows users to search for a medicine and get the nearest stores that have it.
    Query Params:
        medicine_name (str): Name of the medicine to search for
        lat (float): User's latitude
        lon (float): User's longitude

    Example:
        /api/users/search_medicine?medicine_name=Paracetamol&lat=30.9009&lon=75.8572
    """
    return user_controller.search_medicine()


@user_bp.route("/nearest_stores", methods=["GET"])
def get_nearest_stores():
    """
    Returns the nearest medical stores to the given location (regardless of medicine).
    Query Params:
        lat (float): User's latitude
        lon (float): User's longitude
    """
    return user_controller.get_nearest_stores()


@user_bp.route("/stores_within_radius", methods=["GET"])
def get_stores_within_radius():
    """
    Returns medical stores within a specified radius from the given location.
    Query Params:
        lat (float): User's latitude
        lon (float): User's longitude
        radius_km (float): Maximum distance in kilometers to search for stores (optional, default: 10km)
    """
    return user_controller.get_stores_within_radius()


@user_bp.route("/store_details/<string:store_id>", methods=["GET"])
def get_store_details(store_id):
    """
    Get detailed information about a specific store for the user.
    Example:
        /api/users/store_details/2
    """
    return user_controller.get_store_details(store_id)