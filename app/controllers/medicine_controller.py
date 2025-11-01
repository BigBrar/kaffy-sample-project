from flask import request, jsonify
from app.models.medicine_model import Medicine, MedicineModel
from app.models.store_model import StoreModel
from app.utils.validators import check_required_fields

def get_all_medicines(current_user):
    # Check if store_id is provided as a query parameter
    store_id = request.args.get("store_id")
    
    if store_id:
        # Validate that the store exists and belongs to the current user
        store = StoreModel.find_by_id(store_id)
        if not store:
            return jsonify({"message": "Store not found"}), 404
            
        if store.get("owner_id") != current_user["id"]:
            return jsonify({"message": "Access denied. You don't own this store."}), 403
            
        # Get medicines for the specified store
        medicines = MedicineModel.get_all_medicines_for_store(store_id)
    else:
        # Backward compatibility: get medicines for all stores owned by the user
        user_stores = StoreModel.find_by_owner(current_user["id"])
        medicines = []
        for store in user_stores:
            store_medicines = MedicineModel.get_all_medicines_for_store(store["id"])
            medicines.extend(store_medicines)
    
    return jsonify(medicines), 200

def get_medicine(current_user, medicine_id):
    medicine = MedicineModel.find_medicine_by_id(current_user["id"], medicine_id)
    if medicine:
        return jsonify(medicine), 200
    return jsonify({"message": "Medicine not found"}), 404

def create_medicine(current_user):
    data = request.get_json()
    if not data:
        return jsonify({"message": "No input data provided"}), 400

    # Check if store_id is provided, otherwise use the current user's ID (backward compatibility)
    store_id = data.get("store_id")
    
    if store_id:
        # Validate that the store exists and belongs to the current user
        store = StoreModel.find_by_id(store_id)
        if not store:
            return jsonify({"message": "Store not found"}), 404
            
        if store.get("owner_id") != current_user["id"]:
            return jsonify({"message": "Access denied. You don't own this store."}), 403
    else:
        # Backward compatibility: use current user's ID
        store_id = current_user["id"]

    required_fields = ["name", "manufacturer", "price", "stock"]
    missing_fields = check_required_fields(data, required_fields)
    if missing_fields:
        return jsonify({"message": f"Missing required fields: {', '.join(missing_fields)}"}), 400

    new_medicine = Medicine(
        name=data["name"],
        manufacturer=data["manufacturer"],
        price=data["price"],
        stock=data["stock"]
    )
    if MedicineModel.save(store_id, new_medicine):
        return jsonify({"message": "Medicine created successfully"}), 201
    else:
        return jsonify({"message": "Failed to create medicine"}), 500

def update_medicine(current_user, medicine_id):
    data = request.get_json()
    if not data:
        return jsonify({"message": "No input data provided"}), 400

    # Check if store_id is provided, otherwise use the current user's ID (backward compatibility)
    store_id = data.get("store_id")
    
    if store_id:
        # Validate that the store exists and belongs to the current user
        store = StoreModel.find_by_id(store_id)
        if not store:
            return jsonify({"message": "Store not found"}), 404
            
        if store.get("owner_id") != current_user["id"]:
            return jsonify({"message": "Access denied. You don't own this store."}), 403
    else:
        # Backward compatibility: use current user's ID
        store_id = current_user["id"]

    if not MedicineModel.find_medicine_by_id(store_id, medicine_id):
        return jsonify({"message": "Medicine not found"}), 404

    if MedicineModel.update(store_id, medicine_id, data):
        return jsonify({"message": "Medicine updated successfully"}), 200
    else:
        return jsonify({"message": "Failed to update medicine"}), 500

def delete_medicine(current_user, medicine_id):
    # For delete, we need to find which store the medicine belongs to
    # We'll check all stores owned by the user
    user_stores = StoreModel.find_by_owner(current_user["id"])
    store_id = None
    
    for store in user_stores:
        if MedicineModel.find_medicine_by_id(store["id"], medicine_id):
            store_id = store["id"]
            break
    
    if not store_id:
        return jsonify({"message": "Medicine not found"}), 404

    if MedicineModel.delete(store_id, medicine_id):
        return jsonify({"message": "Medicine deleted successfully"}), 200
    else:
        return jsonify({"message": "Failed to delete medicine"}), 500