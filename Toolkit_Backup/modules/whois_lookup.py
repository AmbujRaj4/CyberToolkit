import whois

def get_whois(domain):
    try:
        w = whois.whois(domain)

        return f"""
Domain   : {w.domain_name}
Registrar: {w.registrar}
Created  : {w.creation_date}
Expires  : {w.expiration_date}
"""
    except Exception as e:
        return f"Error: {e}"
