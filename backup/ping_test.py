import subprocess

def ping_host(target):
    try:
        return subprocess.getoutput(f"ping -c 4 {target}")
    except Exception as e:
        return f"Error: {e}"
