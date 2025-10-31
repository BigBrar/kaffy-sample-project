import json
import uuid

STORES_DB = "app/data/stores.json"

class Store:
    def __init__(self, name, lat, long, location_metadata, owner_id):
        self.id = str(uuid.uuid4())
        self.name = name
        self.lat = lat
        self.long = long
        self.location_metadata = location_metadata
        self.owner_id = owner_id

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "lat": self.lat,
            "long": self.long,
            "location_metadata": self.location_metadata,
            "owner_id": self.owner_id
        }

class StoreModel:
    @staticmethod
    def get_all():
        try:
            with open(STORES_DB, "r") as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    @staticmethod
    def find_by_id(store_id):
        stores = StoreModel.get_all()
        for store in stores:
            if store.get("id") == store_id:
                return store
        return None

    @staticmethod
    def find_by_owner(owner_id):
        stores = StoreModel.get_all()
        return [store for store in stores if store.get("owner_id") == owner_id]

    @staticmethod
    def save(store):
        stores = StoreModel.get_all()
        stores.append(store.to_dict())
        with open(STORES_DB, "w") as f:
            json.dump(stores, f, indent=4)

    @staticmethod
    def update(store_id, data):
        stores = StoreModel.get_all()
        for i, store in enumerate(stores):
            if store.get("id") == store_id:
                store.update(data)
                stores[i] = store
                with open(STORES_DB, "w") as f:
                    json.dump(stores, f, indent=4)
                return True
        return False

    @staticmethod
    def delete(store_id):
        stores = StoreModel.get_all()
        updated_stores = [store for store in stores if store.get("id") != store_id]

        if len(updated_stores) < len(stores):
            with open(STORES_DB, "w") as f:
                json.dump(updated_stores, f, indent=4)
            # Also delete associated medicine inventory
            # We need to import MedicineModel here to avoid circular imports
            from .medicine_model import MedicineModel
            MedicineModel.delete_inventory_for_store(store_id)
            return True
        return False