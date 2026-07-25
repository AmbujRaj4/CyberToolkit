import whois

def get_whois(domain):
    try:
        w = whois.whois(domain)

        created = w.creation_date
        if isinstance(created, list):
            created = created[0]

        expires = w.expiration_date
        if isinstance(expires, list):
            expires = expires[0]

        return f"""
Domain    : {w.domain_name}
Registrar : {w.registrar}
Created   : {created.strftime('%Y-%m-%d') if created else 'Unknown'}
Expires   : {expires.strftime('%Y-%m-%d') if expires else 'Unknown'}
"""
    except Exception as e:
        return f"Error: {e}"
