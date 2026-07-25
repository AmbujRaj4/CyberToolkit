import subprocess
import re

def scan_connected_devices():
    print("\nScanning current LAN...\n")

    try:
        output = subprocess.check_output(
            "ifconfig",
            shell=True,
            text=True
        )

        match = re.search(r"inet ([0-9]+\.[0-9]+\.[0-9]+)\.", output)

        if not match:
            print("Network not found")
            return

        subnet = match.group(1) + ".0/24"

        print("Network :", subnet)
        print()

        subprocess.call(f"nmap -sn {subnet}", shell=True)

    except Exception as e:
        print("Scan Failed :", e)
