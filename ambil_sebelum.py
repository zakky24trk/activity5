from getpass import getpass
from xml.dom import minidom
from ncclient import manager

with manager.connect(
    host="192.168.56.101",
    port=830,
    username="cisco",
    password=getpass("Password router: "),
    hostkey_verify=False,
) as m:
    reply = m.get_config(source="running")

hasil = minidom.parseString(reply.xml).toprettyxml(indent="  ")
with open("config_sebelum.xml", "w", encoding="utf-8") as f:
    f.write(hasil)

print(hasil)
print("Tersimpan di config_sebelum.xml")