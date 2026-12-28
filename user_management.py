
import json
import os

DATA_FILE = "data/users.json"


def load_users():
    """Membaca data pengguna dari file JSON."""
    if not os.path.exists(DATA_FILE):
        return {}

    with open(DATA_FILE, "r") as file:
        return json.load(file)


def save_users(users):
    """Menyimpan data pengguna ke file JSON."""
    with open(DATA_FILE, "w") as file:
        json.dump(users, file, indent=4)


def add_user(username, password, role="User"):
    """Menambahkan pengguna baru."""
    users = load_users()

    if username in users:
        print("Username sudah terdaftar!")
        return False

    users[username] = {
        "password": password,
        "role": role
    }

    save_users(users)
    print("Pengguna berhasil ditambahkan!")
    return True


def view_users():
    """Menampilkan seluruh pengguna."""
    users = load_users()

    if not users:
        print("Belum ada pengguna.")
        return

    print("\n=== DAFTAR PENGGUNA ===")

    for username, data in users.items():
        print(f"Username : {username}")
        print(f"Role     : {data['role']}")
        print("----------------------")


def delete_user(username):
    """Menghapus pengguna berdasarkan username."""
    users = load_users()

    if username not in users:
        print("Pengguna tidak ditemukan!")
        return False

    del users[username]
    save_users(users)

    print(f"Pengguna {username} berhasil dihapus!")
    return True

###
def update_user_role(username, new_role):
    """Mengubah role pengguna."""
    users = load_users()

    if username not in users:
        print("Pengguna tidak ditemukan!")
        return False

    if new_role not in ["Admin", "User"]:
        print("Role harus Admin atau User!")
        return False

    users[username]["role"] = new_role
    save_users(users)

    print(f"Role {username} berhasil diubah menjadi {new_role}!")
    return True
