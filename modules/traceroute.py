import subprocess

def trace_host(target):
    try:
        return subprocess.getoutput(f"traceroute {target}")
    except Exception as e:
        return f"Error: {e}"
