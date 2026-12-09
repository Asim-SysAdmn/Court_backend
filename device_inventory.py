# Day 16 - Network Device Inventory

devices = [
    {"name":"Router1", "ip":"192.168.10.10", "Vendor":"MikroTik"},
    {"name":"Router2", "ip":"192.168.20.10", "Vendor" :"CISCO"},
    {"name":"Switch1", "ip":"192.168.30.10", "Vendor":"Fortinet"}
]
print("PRINT DEVICES INVENTORY")
print("===============")


# Day 16 - Network Device Inventory

devices = [
    {"name": "Router-1", "ip": "192.168.10.200", "vendor": "MikroTik"},
    {"name": "Switch-1", "ip": "192.168.10.2", "vendor": "Cisco"},
    {"name": "Firewall-1", "ip": "192.168.10.3", "vendor": "Fortinet"}
]

print("NETWORK DEVICE INVENTORY")
print("=========================")

for device in devices:
    print(f"Name: {device['name']}")
    print(f"IP: {device['ip']}")
    print(f"Vendor: {device['vendor']}")
    print("-------------------------")
