# 🔐 Cryptography Security Application

## 📌 Project Description
This project is a simple security application built using Python.  
It demonstrates basic cryptography concepts including hashing, encryption, and data integrity verification.

---

## ⚙️ Features

### 1. SHA-256 Hashing
The application generates a SHA-256 hash for any input message.  
This hash acts as a digital fingerprint of the data and helps verify integrity.

### 2. Caesar Cipher Encryption
The application uses a simple Caesar cipher to encrypt and decrypt text by shifting letters by a fixed value (shift = 3).

### 3. Integrity Verification
After decrypting the message, the program compares the original hash with the new hash to ensure that the data has not been altered.

---

## 🧠 How It Works

1. The user enters a message.
2. The program generates a SHA-256 hash of the message.
3. The message is encrypted using Caesar cipher.
4. The encrypted message is decrypted back.
5. The program compares hashes to verify integrity.

---

## ▶️ Example Output

Enter a message: hello

Original Hash: 2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824  
Encrypted: khoor  
Decrypted: hello  
Integrity Verified ✔️

---

## 🛠️ Technologies Used
- Python
- hashlib (for SHA-256)

---

## 🎯 Learning Outcomes
This project demonstrates:
- 3.1 Understanding randomness in cryptographic strength
- 4.1 Simple substitution cipher (Caesar cipher)
- 4.2 SHA-256 hash for integrity verification

---

## 👩‍💻 Author
Student Project – Cryptography Assignment