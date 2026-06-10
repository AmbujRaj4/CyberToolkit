import subprocess

def quick_scan(target):
    return subprocess.getoutput(f"nmap {target}")

def service_scan(target):
    return subprocess.getoutput(f"nmap -sV {target}")

def os_scan(target):
    return subprocess.getoutput(f"nmap -O {target}")

def full_scan(target):
    return subprocess.getoutput(f"nmap -p- {target}")
