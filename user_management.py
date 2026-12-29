
import json
import os
import hashlib
import secrets

DATA_FILE = "data/users.json"
ITERATIONS = 100_000


def load_users():
    """Membaca data pengguna dari file JSON."""
    if not os.path.exists(DATA_FILE):
        return []

    with open(DATA_FILE, "r") as file:
        return json.load(file)


def save_users(users):
    """Menyimpan data pengguna ke file JSON."""
    with open(DATA_FILE, "w") as file:
        json.dump(users, file, indent=4)


def hash_password(password, salt):
    """Menghasilkan hash password menggunakan PBKDF2-HMAC-SHA256."""
    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        bytes.fromhex(salt),
        ITERATIONS
    ).hex()


def add_user(username, password, role="User"):
    """Menambahkan pengguna baru dengan password yang di-hash."""
    users = load_users()

    if any(user["username"] == username for user in users):
        print("Username sudah terdaftar!")
        return False

    if role not in ["Admin", "User"]:
        print("Role harus Admin atau User!")
        return False

    salt = secrets.token_hex(16)
    password_hash = hash_password(password, salt)

    new_user = {
        "username": username,
        "salt": salt,
        "password_hash": password_hash,
        "role": role
    }

    users.append(new_user)
    save_users(users)

    print("Pengguna berhasil ditambahkan!")
    return True


def view_users():
    """Menampilkan seluruh pengguna tanpa membuka data password."""
    users = load_users()

    if not users:
        print("Belum ada pengguna.")
        return

    print("\n=== DAFTAR PENGGUNA ===")

    for user in users:
        print(f"Username : {user['username']}")
        print(f"Role     : {user['role']}")
        print("----------------------")


def delete_user(username):
    """Menghapus pengguna berdasarkan username."""
    users = load_users()

    for user in users:
        if user["username"] == username:
            users.remove(user)
            save_users(users)

            print(f"Pengguna {username} berhasil dihapus!")
            return True

    print("Pengguna tidak ditemukan!")
    return False


def update_user_role(username, new_role):
    """Mengubah role pengguna."""
    users = load_users()

    if new_role not in ["Admin", "User"]:
        print("Role harus Admin atau User!")
        return False

    for user in users:
        if user["username"] == username:
            user["role"] = new_role
            save_users(users)

            print(f"Role {username} berhasil diubah menjadi {new_role}!")
            return True

    print("Pengguna tidak ditemukan!")
    return False
