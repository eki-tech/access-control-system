import unittest
import os
import json
import tempfile
import hashlib

import user_management
from role_access import check_access


class TestUserManagement(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.old_file = user_management.DATA_FILE
        user_management.DATA_FILE = os.path.join(
            self.temp_dir.name, "users.json"
        )

        with open(user_management.DATA_FILE, "w") as file:
            json.dump([], file)

    def tearDown(self):
        user_management.DATA_FILE = self.old_file
        self.temp_dir.cleanup()

    def test_add_user(self):
        self.assertTrue(user_management.add_user("rasya", "password123"))

    def test_duplicate_user(self):
        user_management.add_user("rasya", "password123")
        self.assertFalse(user_management.add_user("rasya", "password456"))

    def test_password_hashing(self):
        user_management.add_user("rasya", "password123")
        user = user_management.load_users()[0]

        self.assertNotIn("password", user)
        self.assertIn("salt", user)
        self.assertIn("password_hash", user)

        expected = hashlib.pbkdf2_hmac(
            "sha256", b"password123",
            bytes.fromhex(user["salt"]), 100_000
        ).hex()

        self.assertEqual(user["password_hash"], expected)

    def test_delete_user(self):
        user_management.add_user("rasya", "password123")
        self.assertTrue(user_management.delete_user("rasya"))

    def test_update_role(self):
        user_management.add_user("rasya", "password123")
        self.assertTrue(user_management.update_user_role("rasya", "Admin"))

    def test_admin_access(self):
        self.assertTrue(check_access("Admin", "manage_users"))

    def test_user_access_denied(self):
        self.assertFalse(check_access("User", "manage_users"))


if __name__ == "__main__":
    unittest.main()
