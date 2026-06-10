import socket
import ssl
import requests
import whois
from datetime import datetime

def website_analyzer(domain):
    report = []

    try:
        ip = socket.gethostbyname(domain)
        report.append(f"Domain      : {domain}")
        report.append(f"IP Address  : {ip}")
    except:
        report.append("IP Lookup Failed")

    try:
        w = whois.whois(domain)

        report.append(f"Registrar   : {w.registrar}")
        report.append(f"Created     : {w.creation_date}")
        report.append(f"Expires     : {w.expiration_date}")
    except:
        report.append("WHOIS Lookup Failed")

    try:
        context = ssl.create_default_context()

        with context.wrap_socket(
            socket.socket(),
            server_hostname=domain
        ) as s:

            s.settimeout(10)
            s.connect((domain, 443))

            cert = s.getpeercert()

            expiry = cert["notAfter"]

            expire_date = datetime.strptime(
                expiry,
                "%b %d %H:%M:%S %Y %Z"
            )

            days_left = (expire_date - datetime.utcnow()).days

            report.append(f"SSL Expiry  : {expire_date}")
            report.append(f"Days Left   : {days_left}")

            if days_left > 30:
                report.append("SSL Status  : VALID")
            else:
                report.append("SSL Status  : EXPIRING SOON")

    except:
        report.append("SSL Check Failed")

    try:
        r = requests.get(
            f"https://{domain}",
            timeout=10
        )

        report.append(f"HTTP Code   : {r.status_code}")

        server = r.headers.get("Server", "Unknown")
        report.append(f"Server      : {server}")

        security_headers = [
            "Strict-Transport-Security",
            "Content-Security-Policy",
            "X-Frame-Options",
            "X-Content-Type-Options"
        ]

        report.append("")
        report.append("Security Headers:")

        for h in security_headers:
            if h in r.headers:
                report.append(f"[OK] {h}")
            else:
                report.append(f"[MISSING] {h}")

    except:
        report.append("HTTP Analysis Failed")

    report.append("")
    report.append("Subdomains:")

    subs = [
       "www",
       "mail",
       "ftp",
       "vpn",
       "api",
       "dev",
       "test",
       "blog",
       "ns1",
       "ns2"
     ]

    for sub in subs:
        host = f"{sub}.{domain}"

        try:
           ip = socket.gethostbyname(host)
           report.append(f"{host} -> {ip}")
        except:
           pass
    # DNS Records

    try:
        import subprocess

        report.append("")
        report.append("DNS Records:")

        for record in ["A", "MX", "NS", "TXT"]:
             try:
                  output = subprocess.check_output(
                  ["dig", domain, record, "+short"],
                  text=True
                 )

                  if output.strip():
                      report.append(f"\n[{record}]")
                      report.append(output.strip())

             except:
                pass

    except:
        report.append("DNS Lookup Failed")

    try:
        report.append("")
        report.append("CDN Detection:")

        cdn_keywords = [
            "cloudflare",
            "akamai",
            "fastly",
            "cloudfront"
        ]

        headers = str(r.headers).lower()

        found = False

        for cdn in cdn_keywords:
             if cdn in headers:
                 report.append(f"Detected: {cdn}")
                 found = True

        if not found:
             report.append("No CDN Detected")

    except:
          pass

    try:
        issuer = cert.get("issuer")

        report.append("")
        report.append(f"SSL Issuer : {issuer}")

    except:
         pass
    return "\n".join(report)
