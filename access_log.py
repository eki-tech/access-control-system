import csv
import os
from datetime import datetime

LOG_FILE = os.path.join("reports", "access_history.csv")
HEADERS = ["timestamp", "username", "activity", "status"]


def init_log_file():
    os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)
    if not os.path.exists(LOG_FILE) or os.path.getsize(LOG_FILE) == 0:
        with open(LOG_FILE, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(HEADERS)



def catat_aktivitas(username, activity, status):
    init_log_file()
    waktu = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([waktu, username, activity, status])
        