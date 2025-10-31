from flask import request, jsonify
from app.models.store_model import Store, StoreModel
from app.utils.validators import check_required_fields

def get_all_stores(current_user):
    """Get all stores owned by the logged-in user."""
    stores = StoreModel.find_by_owner(current_user["id"])
    return jsonify(stores), 200

def get_store(current_user, store_id):
    """Get a specific store by its ID."""
    store = StoreModel.find_by_id(store_id)
    if not store or store["owner_id"] != current_user["id"]:
        return jsonify({"message": "Store not found or access denied"}), 404
    return jsonify(store), 200

def create_store(current_user):
    """Create a new store for the logged-in user."""
    data = request.get_json()
    if not data:
        return jsonify({"message": "No input data provided"}), 400

    required_fields = ["name", "lat", "long", "location_metadata"]
    missing_fields = check_required_fields(data, required_fields)
    if missing_fields:
        return jsonify({"message": f"Missing required fields: {', '.join(missing_fields)}"}), 400

    # Validate that location_metadata is a list
    if not isinstance(data["location_metadata"], list):
        return jsonify({"message": "location_metadata must be a list"}), 400

    new_store = Store(
        name=data["name"],
        lat=data["lat"],
        long=data["long"],
        location_metadata=data["location_metadata"],
        owner_id=current_user["id"]
    )
    StoreModel.save(new_store)
    return jsonify({"message": "Store created successfully", "store": new_store.to_dict()}), 201

def update_store(current_user, store_id):
    """Update an existing store."""
    store = StoreModel.find_by_id(store_id)
    if not store or store["owner_id"] != current_user["id"]:
        return jsonify({"message": "Store not found or access denied"}), 404

    data = request.get_json()
    if not data:
        return jsonify({"message": "No input data provided"}), 400

    StoreModel.update(store_id, data)
    return jsonify({"message": "Store updated successfully"}), 200

def delete_store(current_user, store_id):
    """Delete a store."""
    store = StoreModel.find_by_id(store_id)
    if not store or store["owner_id"] != current_user["id"]:
        return jsonify({"message": "Store not found or access denied"}), 404

    if StoreModel.delete(store_id):
        return jsonify({"message": "Store and associated inventory deleted successfully"}), 200
    return jsonify({"message": "Failed to delete store"}), 500