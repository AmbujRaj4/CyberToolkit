import socket
import subprocess
import requests
import re

def run_cmd(cmd):
    try:
        return subprocess.check_output(
            cmd,
            shell=True,
            text=True,
            stderr=subprocess.DEVNULL
        ).strip()
    except:
        return "Unavailable"

def network_report():
    report = []

    report.append("===== NETWORK REPORT =====\n")

    # Hostname
    hostname = socket.gethostname()
    report.append(f"Hostname      : {hostname}")

    # Local IP
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        local_ip = s.getsockname()[0]
        s.close()
        report.append(f"Local IP      : {local_ip}")
    except:
        report.append("Local IP      : Failed")

    # Public IP
    try:
        public_ip = requests.get(
            "https://api.ipify.org",
            timeout=10
        ).text.strip()

        report.append(f"Public IP     : {public_ip}")
    except:
        report.append("Public IP     : Failed")

    # Gateway
    report.append("")
    report.append("Default Gateway:")

    gateway = run_cmd("ip route | grep default")

    if gateway != "Unavailable":
        report.append(gateway)
    else:
        report.append("Gateway Detection Failed")

    # DNS
    report.append("")
    report.append("DNS Servers:")

    try:
        with open("/etc/resolv.conf") as f:
            found = False

            for line in f:
                if "nameserver" in line:
                    report.append(line.strip())
                    found = True

            if not found:
                report.append("No DNS Found")
    except:
        report.append("DNS Lookup Failed")

    # Interfaces
    report.append("")
    report.append("Interfaces:")

    interfaces = run_cmd("ip -brief addr")

    if interfaces != "Unavailable":
        report.append(interfaces)
    else:
        report.append("Interface Information Unavailable")

    # MAC Address
    report.append("")
    report.append("MAC Addresses:")

    macs = run_cmd("ip link")

    if macs != "Unavailable":
        for line in macs.splitlines():
            if "link/" in line:
                report.append(line.strip())
    else:
        report.append("MAC Detection Failed")

    # Routing Table
    report.append("")
    report.append("Routing Table:")

    routes = run_cmd("ip route")

    if routes != "Unavailable":
        report.append(routes)
    else:
        report.append("Routing Table Unavailable")

    # ARP Table
    report.append("")
    report.append("ARP Table:")

    arp = run_cmd("ip neigh")

    if arp != "Unavailable":
        report.append(arp)
    else:
        report.append("ARP Table Unavailable")

    # Traceroute
    report.append("")
    report.append("Traceroute (8.8.8.8):")

    trace = run_cmd("traceroute -m 5 8.8.8.8")

    if trace != "Unavailable":
        report.append(trace)
    else:
        report.append("Traceroute Failed")

    # Next Hop Analysis
    report.append("")
    report.append("Next Hop Analysis:")

    try:
        match = re.search(
            r"\n\s*1\s+([0-9.]+)",
            trace
        )

        if match:
            report.append(
                f"Next Hop IP : {match.group(1)}"
            )
        else:
            report.append(
                "Next Hop Detection Failed"
            )

    except:
        report.append(
            "Next Hop Detection Failed"
        )

    # Save Report
    try:
        with open(
            "reports/network_report.txt",
            "w"
        ) as f:
            f.write("\n".join(report))
    except:
        pass

    return "\n".join(report)
