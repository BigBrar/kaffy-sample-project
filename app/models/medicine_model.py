import json
import uuid

MEDICAL_DATA_DB = "app/data/medical_data.json"

class Medicine:
    def __init__(self, name, manufacturer, price, stock):
        self.id = str(uuid.uuid4())
        self.name = name
        self.manufacturer = manufacturer
        self.price = price
        self.stock = stock

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "manufacturer": self.manufacturer,
            "price": self.price,
            "stock": self.stock
        }

class MedicineModel:
    @staticmethod
    def get_all_medicines_for_store(store_id):
        try:
            # First, find the store to get the owner_id
            # Import StoreModel here to avoid circular imports
            from .store_model import StoreModel
            store = StoreModel.find_by_id(store_id)
            if not store:
                return []
            
            owner_id = store.get("owner_id")
            if not owner_id:
                return []
                
            with open(MEDICAL_DATA_DB, "r") as f:
                data = json.load(f)
                return data.get(owner_id, [])
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    @staticmethod
    def find_medicine_by_id(store_id, medicine_id):
        medicines = MedicineModel.get_all_medicines_for_store(store_id)
        for medicine in medicines:
            if medicine["id"] == medicine_id:
                return medicine
        return None

    @staticmethod
    def save(store_id, medicine):
        # First, find the store to get the owner_id
        from .store_model import StoreModel
        store = StoreModel.find_by_id(store_id)
        if not store:
            return False
            
        owner_id = store.get("owner_id")
        if not owner_id:
            return False
        
        try:
            with open(MEDICAL_DATA_DB, "r") as f:
                data = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            data = {}

        if owner_id not in data:
            data[owner_id] = []
        
        data[owner_id].append(medicine.to_dict())

        with open(MEDICAL_DATA_DB, "w") as f:
            json.dump(data, f, indent=4)
        return True

    @staticmethod
    def update(store_id, medicine_id, updated_data):
        # First, find the store to get the owner_id
        from .store_model import StoreModel
        store = StoreModel.find_by_id(store_id)
        if not store:
            return False
            
        owner_id = store.get("owner_id")
        if not owner_id:
            return False
        
        try:
            with open(MEDICAL_DATA_DB, "r") as f:
                data = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return False

        if owner_id in data:
            medicines = data[owner_id]
            for i, medicine in enumerate(medicines):
                if medicine["id"] == medicine_id:
                    medicines[i].update(updated_data)
                    break
            
            with open(MEDICAL_DATA_DB, "w") as f:
                json.dump(data, f, indent=4)
            return True
        return False

    @staticmethod
    def delete(store_id, medicine_id):
        # First, find the store to get the owner_id
        from .store_model import StoreModel
        store = StoreModel.find_by_id(store_id)
        if not store:
            return False
            
        owner_id = store.get("owner_id")
        if not owner_id:
            return False
        
        try:
            with open(MEDICAL_DATA_DB, "r") as f:
                data = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return False

        if owner_id in data:
            medicines = data[owner_id]
            data[owner_id] = [med for med in medicines if med["id"] != medicine_id]

            with open(MEDICAL_DATA_DB, "w") as f:
                json.dump(data, f, indent=4)
            return True
        return False

    @staticmethod
    def delete_inventory_for_store(store_id):
        # First, find the store to get the owner_id
        from .store_model import StoreModel
        store = StoreModel.find_by_id(store_id)
        if not store:
            return False
            
        owner_id = store.get("owner_id")
        if not owner_id:
            return False
        
        try:
            with open(MEDICAL_DATA_DB, "r") as f:
                data = json.load(f)
            
            if owner_id in data:
                del data[owner_id]
                with open(MEDICAL_DATA_DB, "w") as f:
                    json.dump(data, f, indent=4)
                return True
        except (FileNotFoundError, json.JSONDecodeError):
            pass # File might not exist or be empty, which is fine
        return False