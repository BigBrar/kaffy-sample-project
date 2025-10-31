from flask import request, jsonify
from app.models.medicine_model import MedicineModel
from app.models.store_model import StoreModel
from app.utils.distance_calc import haversine_distance

def search_medicine():
    medicine_name = request.args.get("medicine_name")
    user_lat = request.args.get("lat", type=float)
    user_lon = request.args.get("lon", type=float)

    if not medicine_name or user_lat is None or user_lon is None:
        return jsonify({
            "error": "Missing required query parameters: medicine_name, lat, lon"
        }), 400

    all_stores = StoreModel.get_all()
    found_stores = []

    for store_data in all_stores:
        store_id = store_data["id"]
        medicines_in_store = MedicineModel.get_all_medicines_for_store(store_id)
        
        for medicine in medicines_in_store:
            if medicine["name"].lower() == medicine_name.lower() and medicine["stock"] > 0:
                # Using the new lat/long fields
                store_lat = float(store_data["lat"])
                store_lon = float(store_data["long"])

                distance = haversine_distance(user_lat, user_lon, store_lat, store_lon)
                found_stores.append({
                    "store_id": store_data["id"],
                    "store_name": store_data["name"],
                    "store_location": {
                        "lat": store_data["lat"],
                        "long": store_data["long"],
                        "location_metadata": store_data["location_metadata"]
                    },
                    "medicine_name": medicine["name"],
                    "medicine_price": medicine["price"],
                    "medicine_stock": medicine["stock"],
                    "distance_km": round(distance, 2)
                })
                break # Found the medicine in this store, move to next store

    # Sort by distance
    found_stores.sort(key=lambda x: x["distance_km"])

    if not found_stores:
        return jsonify({"message": f"No stores found with {medicine_name} in stock near your location."}), 404

    return jsonify(found_stores), 200

def get_nearest_stores():
    user_lat = request.args.get("lat", type=float)
    user_lon = request.args.get("lon", type=float)

    if user_lat is None or user_lon is None:
        return jsonify({
            "error": "Missing required query parameters: lat, lon"
        }), 400

    all_stores = StoreModel.get_all()
    stores_with_distance = []

    for store_data in all_stores:
        # Using the new lat/long fields
        store_lat = float(store_data["lat"])
        store_lon = float(store_data["long"])

        distance = haversine_distance(user_lat, user_lon, store_lat, store_lon)
        stores_with_distance.append({
            "store_id": store_data["id"],
            "store_name": store_data["name"],
            "store_location": {
                "lat": store_data["lat"],
                "long": store_data["long"],
                "location_metadata": store_data["location_metadata"]
            },
            "distance_km": round(distance, 2)
        })
    
    stores_with_distance.sort(key=lambda x: x["distance_km"])

    if not stores_with_distance:
        return jsonify({"message": "No stores found."}), 404

    return jsonify(stores_with_distance), 200

def get_stores_within_radius():
    user_lat = request.args.get("lat", type=float)
    user_lon = request.args.get("lon", type=float)
    radius_km = request.args.get("radius_km", default=10.0, type=float)

    if user_lat is None or user_lon is None:
        return jsonify({
            "error": "Missing required query parameters: lat, lon"
        }), 400

    all_stores = StoreModel.get_all()
    stores_within_radius = []

    for store_data in all_stores:
        # Using the new lat/long fields
        store_lat = float(store_data["lat"])
        store_lon = float(store_data["long"])

        distance = haversine_distance(user_lat, user_lon, store_lat, store_lon)
        
        # Only include stores within the specified radius
        if distance <= radius_km:
            stores_within_radius.append({
                "store_id": store_data["id"],
                "store_name": store_data["name"],
                "store_location": {
                    "lat": store_data["lat"],
                    "long": store_data["long"],
                    "location_metadata": store_data["location_metadata"]
                },
                "distance_km": round(distance, 2)
            })
    
    stores_within_radius.sort(key=lambda x: x["distance_km"])

    if not stores_within_radius:
        return jsonify({"message": f"No stores found within {radius_km}km."}), 404

    return jsonify(stores_within_radius), 200

def get_store_details(store_id):
    store = StoreModel.find_by_id(store_id)
    if not store:
        return jsonify({"message": "Store not found"}), 404
    
    medicines = MedicineModel.get_all_medicines_for_store(store_id)
    store_details = store
    store_details["inventory"] = medicines

    return jsonify(store_details), 200
