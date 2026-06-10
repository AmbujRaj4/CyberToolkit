import requests
import ipaddress

def ip_lookup(ip):
    try:
        # Private IP check
        if ipaddress.ip_address(ip).is_private:
            return f"""
IP        : {ip}
Type      : Private IP Address
Location  : Local Network (LAN)
"""

        r = requests.get(
            f"http://ip-api.com/json/{ip}",
            timeout=10
        )

        data = r.json()

        if data.get("status") != "success":
            return "Invalid IP or lookup failed"

        return f"""
IP        : {data.get('query')}
Country   : {data.get('country')}
Region    : {data.get('regionName')}
City      : {data.get('city')}
ZIP       : {data.get('zip')}
ISP       : {data.get('isp')}
Timezone  : {data.get('timezone')}
Latitude  : {data.get('lat')}
Longitude : {data.get('lon')}
"""

    except Exception as e:
        return f"Error: {e}"
