import json
import os

from werkzeug.security import generate_password_hash, check_password_hash

# users.json is stored next to this file and is created automatically.
# It is listed in .gitignore, so it never gets uploaded to GitHub.
USERS_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'users.json')


class Database:

    def _load(self):
        if not os.path.exists(USERS_FILE):
            return {}
        with open(USERS_FILE, 'r') as rf:
            return json.load(rf)

    def _save(self, users):
        with open(USERS_FILE, 'w') as wf:
            json.dump(users, wf, indent=4)

    def insert(self, name, email, password):
        users = self._load()

        if email in users:
            return 0

        # Only a hash of the password is stored, never the password itself.
        users[email] = [name, generate_password_hash(password)]
        self._save(users)
        return 1

    def search(self, email, password):
        users = self._load()

        if email in users and check_password_hash(users[email][1], password):
            return 1
        return 0
