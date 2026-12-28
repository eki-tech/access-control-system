import json
import os
import hashlib
import secrets
import hmac

USER_FILE = "data/users.json"
MAX_ATTEMPTS = 5
LOCK_DURATION = 30

login_attempts = {}
locked_users = {}


def load_users():
    """Membaca data pengguna dari file JSON."""
    if not os.path.exists(USER_FILE):
        return []

    try:
        with open(USER_FILE, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, FileNotFoundError):
        return []


def save_users(users):
    """Menyimpan data pengguna ke file JSON."""
    os.makedirs("data", exist_ok=True)

    with open(USER_FILE, "w") as file:
        json.dump(users, file, indent=4)


def hash_password(password, salt=None):
    """Mengubah password menjadi hash."""
    if salt is None:
        salt = secrets.token_hex(16)

    hashed = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        bytes.fromhex(salt),
        100000
    )

    return salt, hashed.hex()


def verify_password(password, salt, stored_hash):
    """Memeriksa kecocokan password."""
    _, hashed = hash_password(password, salt)

    return hmac.compare_digest(hashed, stored_hash)


def register(username, password, role="User"):
    """Mendaftarkan pengguna baru."""
    users = load_users()

    if not username or not password:
        return False, "Username dan password tidak boleh kosong."

    if any(user["username"] == username for user in users):
        return False, "Username sudah digunakan."

    if len(password) < 8:
        return False, "Password minimal 8 karakter."

    if role not in ["Admin", "User"]:
        return False, "Role tidak valid."

    salt, password_hash = hash_password(password)

    new_user = {
        "username": username,
        "salt": salt,
        "password_hash": password_hash,
        "role": role
    }

    users.append(new_user)
    save_users(users)

    return True, "Registrasi berhasil."

    current_user = None


def login(username, password):
    """Memvalidasi username dan password pengguna."""
    global current_user

    users = load_users()

    for user in users:
        if user["username"] == username:
            if verify_password(
                password,
                user["salt"],
                user["password_hash"]
            ):
                current_user = user

                return True, f"Selamat datang, {username}!"

            return False, "Password salah."

    return False, "Username tidak ditemukan."


def logout():
    """Mengakhiri sesi pengguna."""
    global current_user

    if current_user is None:
        return False, "Tidak ada pengguna yang sedang login."

    username = current_user["username"]
    current_user = None

    return True, f"{username} berhasil logout."

    current_user = None


import time


def login(username, password):
    """Memvalidasi login dan membatasi percobaan gagal."""
    global current_user

    current_time = time.time()

    if username in locked_users:
        if current_time < locked_users[username]:
            remaining = int(locked_users[username] - current_time) + 1
            return False, f"Akun terkunci. Coba lagi dalam {remaining} detik."

        del locked_users[username]
        login_attempts[username] = 0

    users = load_users()

    for user in users:
        if user["username"] == username:
            if verify_password(password, user["salt"], user["password_hash"]):
                login_attempts[username] = 0
                current_user = user
                return True, f"Selamat datang, {username}!"

            login_attempts[username] = login_attempts.get(username, 0) + 1

            if login_attempts[username] >= MAX_ATTEMPTS:
                locked_users[username] = current_time + LOCK_DURATION
                return False, "Terlalu banyak percobaan gagal. Akun terkunci 30 detik."

            remaining = MAX_ATTEMPTS - login_attempts[username]
            return False, f"Password salah. Sisa percobaan: {remaining}"

    return False, "Username tidak ditemukan."


def logout():
    """Mengakhiri sesi pengguna."""
    global current_user

    if current_user is None:
        return False, "Tidak ada pengguna yang sedang login."

    username = current_user["username"]
    current_user = None

    return True, f"{username} berhasil logout."