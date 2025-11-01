from flask import Blueprint
from app.controllers import medicine_controller
from app.utils.decorators import token_required

medicine_bp = Blueprint("medicine", __name__, url_prefix="/api/medicines")

@medicine_bp.route("/", methods=["GET"])
@token_required
def get_all_medicines(current_user):
    """
    Get all medicines for the logged-in store owner.
    
    Query Parameters (optional):
    - store_id: string - Filter medicines by specific store ID
    
    Note: If store_id is not provided, returns medicines from all stores
    owned by the authenticated user. If store_id is provided, validates
    that the user owns the specified store before returning its medicines.
    """
    return medicine_controller.get_all_medicines(current_user)

@medicine_bp.route("/<string:medicine_id>", methods=["GET"])
@token_required
def get_medicine(current_user, medicine_id):
    """
    Get a specific medicine by its ID.
    """
    return medicine_controller.get_medicine(current_user, medicine_id)

@medicine_bp.route("/", methods=["POST"])
@token_required
def create_medicine(current_user):
    """
    Create a new medicine in the store's inventory.
    
    Request Body (JSON):
    {
        "name": "string",
        "manufacturer": "string", 
        "price": float,
        "stock": integer,
        "store_id": "string (optional) - ID of the store this medicine belongs to"
    }
    
    Note: Store owners with multiple stores should specify the store_id parameter
    to indicate which store the medicine belongs to. If omitted, the medicine
    will be associated with the authenticated user's context (backward compatibility).
    """
    return medicine_controller.create_medicine(current_user)

@medicine_bp.route("/<string:medicine_id>", methods=["PUT"])
@token_required
def update_medicine(current_user, medicine_id):
    """
    Update an existing medicine.
    
    Request Body (JSON):
    {
        "name": "string", (optional)
        "manufacturer": "string", (optional)
        "price": float, (optional)
        "stock": integer, (optional)
        "store_id": "string (optional) - ID of the store this medicine belongs to"
    }
    
    Note: Store owners with multiple stores can specify the store_id parameter
    to indicate which store the medicine belongs to. If omitted, the medicine
    will be associated with the authenticated user's context (backward compatibility).
    """
    return medicine_controller.update_medicine(current_user, medicine_id)

@medicine_bp.route("/<string:medicine_id>", methods=["DELETE"])
@token_required
def delete_medicine(current_user, medicine_id):
    """
    Delete a medicine from the inventory.
    """
    return medicine_controller.delete_medicine(current_user, medicine_id)