
# Daftar hak akses berdasarkan role pengguna

ROLE_PERMISSIONS = {
    "Admin": [
        "manage_users",
        "view_logs",
        "view_reports",
        "profile"
    ],

    "User": [
        "profile"
    ]
}


def check_access(role, menu):
    """Memeriksa apakah pengguna boleh mengakses menu."""

    if role not in ROLE_PERMISSIONS:
        print("Role tidak dikenal!")
        return False

    if menu in ROLE_PERMISSIONS[role]:
        print("Akses diizinkan!")
        return True

    print("Akses ditolak! Kamu tidak memiliki izin.")
    return False


def show_available_menus(role):
    """Menampilkan menu sesuai role pengguna."""

    if role not in ROLE_PERMISSIONS:
        print("Role tidak dikenal!")
        return

    print(f"\n=== MENU {role.upper()} ===")

    for menu in ROLE_PERMISSIONS[role]:
        print(f"- {menu}")
