def device_management():

    while True:

        print("\n===== DEVICE MANAGEMENT =====\n")

        print("1. SSH Connect")
        print("2. HTTPS Management")
        print("3. Command Templates")
        print("0. Back")

        choice = input("\nChoice: ")

        if choice == "1":

            ip = input("IP Address: ")
            user = input("Username: ")

            print("\nSSH Command:")
            print(f"ssh {user}@{ip}")

        elif choice == "2":

            ip = input("IP Address: ")

            print("\nManagement URL:")
            print(f"https://{ip}")

        elif choice == "3":

            command_templates()

        elif choice == "0":

            break

        else:

            print("Invalid Choice")


def command_templates():

    while True:

        print("\n===== COMMAND TEMPLATES =====\n")

        print("1. Cisco")
        print("2. FortiGate")
        print("3. Aruba")
        print("0. Back")

        c = input("\nChoice: ")

        if c == "1":

            print("""
===== CISCO =====

Routing:
- Static Route
- OSPF
- EIGRP
- BGP
- HSRP

Switching:
- VLAN
- Trunk
- Router-on-a-Stick
- STP
- EtherChannel

Security:
- ACL
- NAT
- DHCP
""")

        elif c == "2":

            print("""
===== FORTIGATE =====

- Interface Config
- Static Route
- VLAN
- Firewall Policy
- NAT Policy
- IPSec VPN
- SSL VPN
- SD-WAN
""")

        elif c == "3":

            print("""
===== ARUBA =====

- VLAN
- Trunk
- LACP
- STP
- Port Security
""")

        elif c == "0":

            break

        else:

            print("Invalid Choice")
