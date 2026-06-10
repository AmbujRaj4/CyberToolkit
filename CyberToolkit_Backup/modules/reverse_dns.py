import socket

def reverse_dns(ip):
    try:
        host = socket.gethostbyaddr(ip)
        return f"""
IP       : {ip}
Hostname : {host[0]}
Aliases  : {', '.join(host[1]) if host[1] else 'None'}
"""
    except Exception as e:
        return f"Error: {e}"
