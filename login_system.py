import json
import os
import hashlib

class LoginSystem:
    def __init__(self, filename="admin.json"):
        self.filename = filename
        self.admin_data = self.load_admin()

    def load_admin(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r") as file:
                return json.load(file)
        else:
            return {}

    def save_admin(self):
        with open(self.filename, "w") as file:
            json.dump(self.admin_data, file, indent=4)

    def hash_password(self, password):
        """Return a SHA256 hashed version of the password."""
        return hashlib.sha256(password.encode()).hexdigest()

    def register(self, username, password):
        if username in self.admin_data:
            print("⚠️  Username already exists.")
            return
        self.admin_data[username] = self.hash_password(password)
        self.save_admin()
        print("✅ Admin registered successfully!")

    def login(self, username, password):
        hashed = self.hash_password(password)
        if username in self.admin_data and self.admin_data[username] == hashed:
            print("✅ Login successful. Welcome,", username)
            return True
        print("❌ Invalid username or password.")
        return False
