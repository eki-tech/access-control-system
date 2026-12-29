import csv
import os
from datetime import datetime
from access_log import LOG_FILE, init_log_file

def simpan_laporan_txt():
    init_log_file()
    os.makedirs("reports", exist_ok=True)
    nama_file = os.path.join("reports", f"laporan_aktivitas_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt")
    
    with open(LOG_FILE, mode="r", newline="", encoding="utf-8") as csv_file:
        rows = list(csv.DictReader(csv_file))
    
    with open(nama_file, mode="w", encoding="utf-8") as txt_file:
        txt_file.write("========================================================\n")
        txt_file.write("          LAPORAN AKTIVITAS ACCESS CONTROL SYSTEM\n")
        txt_file.write("========================================================\n")
        txt_file.write(f"Waktu Cetak : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        txt_file.write(f"Total Log   : {len(rows)} aktivitas\n")
        txt_file.write("--------------------------------------------------------\n")
        if not rows:
            txt_file.write("Belum ada data aktivitas yang tercatat.\n")
        else:
            for i, row in enumerate(rows, start=1):
                txt_file.write(f"{i}. [{row['timestamp']}] {row['username']} - {row['activity']} ({row['status']})\n")
        txt_file.write("========================================================\n")
    
    print(f"\nLaporan berhasil disimpan ke: {nama_file}\n")




def ringkasan_laporan():
    init_log_file()
    with open(LOG_FILE, mode="r", newline="", encoding="utf-8") as csv_file:
        rows = list(csv.DictReader(csv_file))
    
    berhasil = sum(1 for r in rows if r["activity"] == "Login" and r["status"] == "Berhasil")
    gagal = sum(1 for r in rows if r["activity"] == "Login" and r["status"] == "Gagal")
    logout = sum(1 for r in rows if r["activity"] == "Logout")
    
    print("\n--- RINGKASAN STATISTIK AKTIVITAS ---")
    print(f"Login Berhasil : {berhasil}")
    print(f"Login Gagal    : {gagal}")
    print(f"Logout         : {logout}")
    print("-------------------------------------\n")
