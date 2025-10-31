import re

def is_valid_email(email):
    """
    Checks if an email address is valid.
    """
    # A simple regex for email validation
    regex = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    return re.match(regex, email)

def check_required_fields(data, fields):
    """
    Checks if all required fields are present in the data.
    """
    missing_fields = [field for field in fields if field not in data]
    return missing_fields
