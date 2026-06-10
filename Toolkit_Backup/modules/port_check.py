import socket

def check_port(host, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(3)

        result = sock.connect_ex((host, int(port)))

        sock.close()

        if result == 0:
            return f"""
Host   : {host}
Port   : {port}
Status : OPEN
"""
        else:
            return f"""
Host   : {host}
Port   : {port}
Status : CLOSED
"""
    except Exception as e:
        return f"Error: {e}"
