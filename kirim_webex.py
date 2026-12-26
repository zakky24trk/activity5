from getpass import getpass
import requests

BASE = "https://webexapis.com/v1"
token = getpass("Webex token: ")
headers = {"Authorization": f"Bearer {token}"}

r = requests.get(f"{BASE}/rooms", headers=headers, params={"max": 100}, timeout=15)
r.raise_for_status()
rooms = r.json()["items"]
for nomor, room in enumerate(rooms, 1):
    print(nomor, room["title"])

pilih = int(input("Nomor room: ")) - 1

pesan = """**Network configuration update (CSR1000v)**
1. Hostname changed to CSR-Kelompok
2. Description added to GigabitEthernet1
3. Loopback10 created with IP 10.10.10.1/24

All changes were applied through NETCONF and verified."""

r = requests.post(
    f"{BASE}/messages",
    headers=headers,
    json={"roomId": rooms[pilih]["id"], "markdown": pesan},
    timeout=15,
)
r.raise_for_status()
print("Pesan terkirim")