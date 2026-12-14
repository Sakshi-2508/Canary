import requests
from datetime import datetime
import getpass
import socket

# ==== FILL THESE IN ====
BOT_TOKEN = "8925339907:AAG3CRKwvdNTBekFf1XmT2929viKZLglNas"
CHAT_ID = "7614719891"
# =======================

def send_alert():
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    user = getpass.getuser()
    pc = socket.gethostname()

    msg = (
        "🐤 Canary Alert\n"
        "🖥️ Your PC was turned on!\n"
        f"👤 User: {user}\n"
        f"💻 PC: {pc}\n"
        f"🕐 Time: {now}"
    )

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    try:
        r = requests.post(url, data={"chat_id": CHAT_ID, "text": msg}, timeout=10)
        print("Sent!" if r.ok else f"Failed: {r.text}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    send_alert()