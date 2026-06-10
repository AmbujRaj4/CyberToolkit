import ssl
import socket
from datetime import datetime


def ssl_audit(domain):

    report = []

    try:

        context = ssl.create_default_context()

        with context.wrap_socket(
            socket.socket(),
            server_hostname=domain
        ) as s:

            s.settimeout(10)
            s.connect((domain, 443))

            cert = s.getpeercert()

        report.append("===== SSL DEEP AUDIT =====\n")

        # Subject
        try:
            subject = dict(x[0] for x in cert["subject"])

            report.append(
                f"Common Name : {subject.get('commonName','N/A')}"
            )

            report.append(
                f"Organization: {subject.get('organizationName','N/A')}"
            )

        except:
            pass

        # Issuer
        try:
            issuer = dict(x[0] for x in cert["issuer"])

            report.append("")
            report.append("Issuer:")

            report.append(
                f"CN  : {issuer.get('commonName','N/A')}"
            )

            report.append(
                f"ORG : {issuer.get('organizationName','N/A')}"
            )

        except:
            pass

        # Expiry
        try:

            expiry = cert["notAfter"]

            exp_date = datetime.strptime(
                expiry,
                "%b %d %H:%M:%S %Y %Z"
            )

            days_left = (
                exp_date - datetime.utcnow()
            ).days

            report.append("")
            report.append(
                f"Expiry Date : {exp_date}"
            )

            report.append(
                f"Days Left   : {days_left}"
            )

            if days_left > 30:
                report.append(
                    "SSL Status  : VALID"
                )
            elif days_left > 0:
                report.append(
                    "SSL Status  : EXPIRING SOON"
                )
            else:
                report.append(
                    "SSL Status  : EXPIRED"
                )

        except:
            pass

        # SAN Domains
        try:

            report.append("")
            report.append(
                "SAN Domains:"
            )

            sans = cert.get(
                "subjectAltName",
                []
            )

            for item in sans[:20]:

                if item[0] == "DNS":

                    report.append(
                        f" - {item[1]}"
                    )

        except:
            pass

        return "\n".join(report)

    except Exception as e:

        return f"SSL Audit Failed: {e}"
