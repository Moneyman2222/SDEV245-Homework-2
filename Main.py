def generate_keys():
    private_key = 7  
    public_key = 13 
    return private_key, public_key

def derive_shared_secret(private_key_a, public_key_b):
    shared_secret = (private_key_a * public_key_b) % 100  
    return shared_secret


def symmetric_encrypt(message, key):
    encrypted_message = ""
    for char in message:
        encrypted_message += chr(ord(char) ^ key)
    return encrypted_message

def symmetric_decrypt(encrypted_message, key):
    decrypted_message = ""
    for char in encrypted_message:
        decrypted_message += chr(ord(char) ^ key) 
    return decrypted_message

# ---Example ---
if __name__ == "__main__":
    message = "HELLO"

    # Alice's side
    alice_private_key, alice_public_key = generate_keys()
    print(f"Alice's Private Key: {alice_private_key}, Public Key: {alice_public_key}")

    # Bob's side
    bob_private_key, bob_public_key = generate_keys()
    print(f"Bob's Private Key: {bob_private_key}, Public Key: {bob_public_key}")

    # Alice sends her public key to Bob, Bob sends his public key to Alice
    shared_secret_alice = derive_shared_secret(alice_private_key, bob_public_key)
    shared_secret_bob = derive_shared_secret(bob_private_key, alice_public_key)

    print(f"Shared Secret (Alice's view): {shared_secret_alice}")
    print(f"Shared Secret (Bob's view): {shared_secret_bob}")

    if shared_secret_alice == shared_secret_bob:
        print("Shared secret successfully established.")
        symmetric_key = shared_secret_alice % 256 

        # Encrypt with symmetric key
        encrypted_msg = symmetric_encrypt(message, symmetric_key)
        print(f"Original Message: {message}")
        print(f"Encrypted Message: {encrypted_msg}")

        # Decrypt with symmetric key
        decrypted_msg = symmetric_decrypt(encrypted_msg, symmetric_key)
        print(f"Decrypted Message: {decrypted_msg}")
    else:
        print("Shared secret derivation failed.")