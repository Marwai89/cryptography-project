import hashlib

def generate_hash(message):
    return hashlib.sha256(message.encode()).hexdigest()
def encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            base = 65 if char.isupper() else 97
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char
    return result

def decrypt(text, shift):
    return encrypt(text, -shift)
def main():
    message = input("Enter a message: ")

    # Hash
    original_hash = generate_hash(message)
    print("Original Hash:", original_hash)

    # Encryption
    shift = 3
    encrypted = encrypt(message, shift)
    print("Encrypted:", encrypted)

    # Decryption
    decrypted = decrypt(encrypted, shift)
    print("Decrypted:", decrypted)

    # Integrity Check
    new_hash = generate_hash(decrypted)

    if original_hash == new_hash:
        print("Integrity Verified ✔️")
    else:
        print("Integrity Failed ❌")

if __name__ == "__main__":
    main()