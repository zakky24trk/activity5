from getpass import getpass
from ncclient import manager

with manager.connect(
    host="192.168.56.101",
    port=830,
    username="cisco",
    password=getpass("Password router: "),
    hostkey_verify=False,
) as m:
    print("Berhasil terhubung lewat NETCONF")
    for cap in m.server_capabilities:
        if "ietf-interfaces" in cap or "Cisco-IOS-XE-native" in cap:
            print(cap)