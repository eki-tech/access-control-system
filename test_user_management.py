
import unittest
import os
import json
import tempfile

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
            json.dump({}, file)

    def tearDown(self):
        user_management.DATA_FILE = self.old_file
        self.temp_dir.cleanup()

    def test_add_user(self):
        result = user_management.add_user("rasya", "password123")
        self.assertTrue(result)

    def test_duplicate_user(self):
        user_management.add_user("rasya", "password123")
        result = user_management.add_user("rasya", "password456")
        self.assertFalse(result)

    def test_delete_user(self):
        user_management.add_user("rasya", "password123")
        result = user_management.delete_user("rasya")
        self.assertTrue(result)

    def test_update_role(self):
        user_management.add_user("rasya", "password123")
        result = user_management.update_user_role("rasya", "Admin")
        self.assertTrue(result)

    def test_admin_access(self):
        self.assertTrue(check_access("Admin", "manage_users"))

    def test_user_access_denied(self):
        self.assertFalse(check_access("User", "manage_users"))


if __name__ == "__main__":
    unittest.main()
