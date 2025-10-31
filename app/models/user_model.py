import json
import uuid
from werkzeug.security import generate_password_hash, check_password_hash

STORE_OWNERS_DB = "app/data/store_owners.json"

class StoreOwner:
    def __init__(self, name, email, password, licensenumber):
        self.id = str(uuid.uuid4())
        self.name = name
        self.email = email
        self.password_hash = generate_password_hash(password)
        self.licensenumber = licensenumber

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "password_hash": self.password_hash,
            "licensenumber": self.licensenumber
        }

    @staticmethod
    def from_dict(data):
        owner = StoreOwner(
            name=data.get("name"),
            email=data.get("email"),
            password="",  # Password is not stored in plain text
            licensenumber=data.get("licensenumber")
        )
        owner.id = data.get("id")
        owner.password_hash = data.get("password_hash")
        return owner

class StoreOwnerModel:
    @staticmethod
    def get_all():
        try:
            with open(STORE_OWNERS_DB, "r") as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    @staticmethod
    def find_by_email(email):
        owners = StoreOwnerModel.get_all()
        for owner in owners:
            if owner.get("email") == email:
                return owner
        return None

    @staticmethod
    def save(owner):
        owners = StoreOwnerModel.get_all()
        owners.append(owner.to_dict())
        with open(STORE_OWNERS_DB, "w") as f:
            json.dump(owners, f, indent=4)

    @staticmethod
    def check_password(owner_data, password):
        return check_password_hash(owner_data["password_hash"], password)