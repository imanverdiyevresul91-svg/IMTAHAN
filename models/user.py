import hashlib
import secrets

class User:
    def __init__(self, user_id, name, surname, email, password, role="customer", is_blocked=False, created_at=""):
        self.id = user_id
        self.name = name
        self.surname = surname
        self.email = email
        self.__password = password  
        self.role = role
        self.is_blocked = is_blocked
        self.created_at = created_at

    @property
    def password(self):
        return self.__password

    @password.setter
    def password(self, new_password):
        self.__password = self.hash_password(new_password)

    @staticmethod
    def hash_password(password):
        salt = secrets.token_hex(8)
        pwd_hash = hashlib.sha256((password + salt).encode('utf-8')).hexdigest()
        return f"{salt}${pwd_hash}"

    @staticmethod
    def verify_password(stored_password, provided_password):
        try:
            salt, pwd_hash = stored_password.split('$')
            check_hash = hashlib.sha256((provided_password + salt).encode('utf-8')).hexdigest()
            return pwd_hash == check_hash
        except:
            return False

    def get_full_name(self):
        return f"{self.name} {self.surname}"

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "surname": self.surname,
            "email": self.email,
            "password": self.__password,
            "role": self.role,
            "is_blocked": self.is_blocked,
            "created_at": self.created_at
        }

class Admin(User):
    def get_dashboard(self):
        return "Admin Panel Dashboard"

class Customer(User):
    def get_dashboard(self):
        return "Customer Panel Dashboard"