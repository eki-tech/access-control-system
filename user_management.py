import json
import os
import hashlib
import secrets

DATA_FILE = "data/users.json"
ITERATIONS = 100_000


def load_users():
    """Membaca dan memvalidasi data pengguna dari JSON."""
    if not os.path.exists(DATA_FILE):
        return []

    try:
        with open(DATA_FILE, "r") as file:
            users = json.load(file)

    except json.JSONDecodeError as error:
        raise ValueError("File JSON rusak atau format JSON tidak valid!") from error

    except OSError as error:
        raise ValueError("File pengguna gagal dibaca!") from error

    if not isinstance(users, list):
        raise ValueError("Format data pengguna harus berupa JSON list!")

    required_fields = {
        "username", "salt", "password_hash", "role"
    }

    for user in users:
        if not isinstance(user, dict):
            raise ValueError("Data pengguna memiliki format yang tidak sesuai!")

        if not required_fields.issubset(user):
            raise ValueError("Data pengguna tidak memiliki field yang lengkap!")

    return users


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

    if not isinstance(username, str) or not username.strip():
        print("Username tidak boleh kosong!")
        return False

    if not isinstance(password, str) or not password.strip():
        print("Password tidak boleh kosong!")
        return False

    if len(password) < 8:
        print("Password minimal 8 karakter!")
        return False

    username = username.strip()

    if role not in ["Admin", "User"]:
        print("Role harus Admin atau User!")
        return False

    try:
        users = load_users()
    except ValueError as error:
        print(error)
        return False

    if any(user["username"] == username for user in users):
        print("Username sudah terdaftar!")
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

    try:
        save_users(users)
    except OSError:
        print("Data pengguna gagal disimpan!")
        return False

    print("Pengguna berhasil ditambahkan!")
    return True


def view_users():
    """Menampilkan seluruh pengguna tanpa membuka data password."""
    try:
        users = load_users()
    except ValueError as error:
        print(error)
        return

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
    try:
        users = load_users()
    except ValueError as error:
        print(error)
        return False

    for user in users:
        if user["username"] == username:
            users.remove(user)

            try:
                save_users(users)
            except OSError:
                print("Data pengguna gagal disimpan!")
                return False

            print(f"Pengguna {username} berhasil dihapus!")
            return True

    print("Pengguna tidak ditemukan!")
    return False


def update_user_role(username, new_role):
    """Mengubah role pengguna."""
    if new_role not in ["Admin", "User"]:
        print("Role harus Admin atau User!")
        return False

    try:
        users = load_users()
    except ValueError as error:
        print(error)
        return False

    for user in users:
        if user["username"] == username:
            user["role"] = new_role

            try:
                save_users(users)
            except OSError:
                print("Data pengguna gagal disimpan!")
                return False

            print(f"Role {username} berhasil diubah menjadi {new_role}!")
            return True

    print("Pengguna tidak ditemukan!")
    return False
