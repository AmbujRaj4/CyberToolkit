import socket
import subprocess

def host_analysis(target):

    report = []

    report.append("===== TARGET HOST ANALYSIS =====\n")
    report.append(f"Target : {target}")

    # Ping Test
    try:
        ping = subprocess.getoutput(
            f"ping -c 4 {target}"
        )

        if "0% packet loss" in ping:
            report.append("Ping   : Reachable")
        else:
            report.append("Ping   : Unreachable")

    except:
        report.append("Ping   : Failed")

    # Reverse DNS
    try:
        hostname = socket.gethostbyaddr(target)[0]

        report.append(
            f"Hostname : {hostname}"
        )

    except:
        report.append(
            "Hostname : Not Found"
        )

    # Traceroute
    try:
        trace = subprocess.getoutput(
            f"traceroute -m 5 {target}"
        )

        report.append("")
        report.append("Traceroute:")
        report.append(trace)

    except:
        report.append(
            "Traceroute Failed"
        )

    # Nmap Quick Scan
    try:
        nmap = subprocess.getoutput(
            f"nmap {target}"
        )

        report.append("")
        report.append("Nmap Scan:")
        report.append(nmap)

    except:
        report.append(
            "Nmap Scan Failed"
        )

    return "\n".join(report)
