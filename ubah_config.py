from getpass import getpass
from xml.dom import minidom
import xml.etree.ElementTree as ET
from ncclient import manager

CONFIG = """
<config xmlns="urn:ietf:params:xml:ns:netconf:base:1.0">
  <native xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-native">
    <hostname>CSR-Kelompok</hostname>
  </native>
  <interfaces xmlns="urn:ietf:params:xml:ns:yang:ietf-interfaces">
    <interface>
      <name>GigabitEthernet1</name>
      <description>Configured by The Kelompok's via NETCONF</description>
    </interface>
    <interface>
      <name>Loopback10</name>
      <type xmlns:ianaift="urn:ietf:params:xml:ns:yang:iana-if-type">ianaift:softwareLoopback</type>
      <enabled>true</enabled>
      <ipv4 xmlns="urn:ietf:params:xml:ns:yang:ietf-ip">
        <address>
          <ip>10.10.10.1</ip>
          <netmask>255.255.255.0</netmask>
        </address>
      </ipv4>
    </interface>
  </interfaces>
</config>
"""

NS = {
    "nat": "http://cisco.com/ns/yang/Cisco-IOS-XE-native",
    "if": "urn:ietf:params:xml:ns:yang:ietf-interfaces",
    "ip": "urn:ietf:params:xml:ns:yang:ietf-ip",
}

with manager.connect(
    host="192.168.56.101",
    port=830,
    username="cisco",
    password=getpass("Password router: "),
    hostkey_verify=False,
) as m:
    m.edit_config(target="running", config=CONFIG)
    reply = m.get_config(source="running")

with open("config_sesudah.xml", "w", encoding="utf-8") as f:
    f.write(minidom.parseString(reply.xml).toprettyxml(indent="  "))

root = ET.fromstring(reply.xml.encode())
hostname = root.findtext(".//nat:native/nat:hostname", namespaces=NS)
interfaces = {
    i.findtext("if:name", namespaces=NS): i
    for i in root.findall(".//if:interfaces/if:interface", NS)
}
gi1 = interfaces.get("GigabitEthernet1")
lo10 = interfaces.get("Loopback10")

cek = {
    "Hostname": hostname == "CSR-Kelompok",
    "Deskripsi GigabitEthernet1": gi1 is not None
    and gi1.findtext("if:description", namespaces=NS)
    == "Configured by The Kelompok's via NETCONF",
    "Loopback10": lo10 is not None
    and lo10.findtext(".//ip:ip", namespaces=NS) == "10.10.10.1",
}

for nama, berhasil in cek.items():
    print(f"{nama}: {'BERHASIL' if berhasil else 'GAGAL'}")
print("Tersimpan di config_sesudah.xml")