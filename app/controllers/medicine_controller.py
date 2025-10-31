from flask import request, jsonify
from app.models.medicine_model import Medicine, MedicineModel
from app.utils.validators import check_required_fields

def get_all_medicines(current_user):
    medicines = MedicineModel.get_all_medicines_for_store(current_user["id"])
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
    MedicineModel.save(current_user["id"], new_medicine)
    return jsonify({"message": "Medicine created successfully"}), 201

def update_medicine(current_user, medicine_id):
    data = request.get_json()
    if not data:
        return jsonify({"message": "No input data provided"}), 400

    if not MedicineModel.find_medicine_by_id(current_user["id"], medicine_id):
        return jsonify({"message": "Medicine not found"}), 404

    MedicineModel.update(current_user["id"], medicine_id, data)
    return jsonify({"message": "Medicine updated successfully"}), 200

def delete_medicine(current_user, medicine_id):
    if not MedicineModel.find_medicine_by_id(current_user["id"], medicine_id):
        return jsonify({"message": "Medicine not found"}), 404

    MedicineModel.delete(current_user["id"], medicine_id)
    return jsonify({"message": "Medicine deleted successfully"}), 200
