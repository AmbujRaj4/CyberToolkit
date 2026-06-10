import ipaddress

def subnet_calc(network):
    try:
        net = ipaddress.ip_network(network, strict=False)

        return f"""
Network ID      : {net.network_address}
Broadcast       : {net.broadcast_address}
Netmask         : {net.netmask}
Wildcard Mask   : {net.hostmask}
Total Hosts     : {net.num_addresses}
Usable Hosts    : {max(net.num_addresses - 2, 0)}
First Host      : {list(net.hosts())[0] if net.num_addresses > 2 else 'N/A'}
Last Host       : {list(net.hosts())[-1] if net.num_addresses > 2 else 'N/A'}
CIDR            : /{net.prefixlen}
"""
    except Exception as e:
        return f"Error: {e}"
