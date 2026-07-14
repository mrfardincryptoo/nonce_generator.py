import secrets

def generate_nonce(length=12):
    # Generates a secure random string to use as a nonce in signing
    return secrets.token_hex(length)

print(f"Secure Nonce for Signing: {generate_nonce()}")
