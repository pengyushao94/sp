# import all package the program need
import hashlib
import secrets

class comm_client:
    def __init__(self, password):
        self.password = password
        self.salt = None
        self.hashed_password = None

    def get_password(self) -> str:
        return self.password
    
    def _generate_salt(self) -> str:
        self.salt = secrets.token_hex(4)
        return self.salt

    def hashing(self) -> str:
        # combine the password and salt
        salted = self._generate_salt() + self.password
        self.hashed_password = hashlib.sha256(salted.encode()).hexdigest()
        return self.hashed_password