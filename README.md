"""
crypto_utils.py – AES-256 CBC Encryption Utilities
Project: Encrypted Android Chat (Web Prototype)
Author: [Your Name] | SyntecxHub Internship
"""

import os
import hashlib
import base64
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

BLOCK_SIZE = 16
KEY_SIZE   = 32


def derive_key(passphrase: str) -> bytes:
    """Derive a 256-bit key from a passphrase using SHA-256."""
    return hashlib.sha256(passphrase.encode('utf-8')).digest()


def encrypt_message(plaintext: str, key: bytes) -> str:
    """
    Encrypt plaintext with AES-256 CBC.
    Returns base64( IV[16] + ciphertext ).
    """
    iv        = os.urandom(BLOCK_SIZE)
    cipher    = AES.new(key, AES.MODE_CBC, iv)
    padded    = pad(plaintext.encode('utf-8'), BLOCK_SIZE)
    encrypted = cipher.encrypt(padded)
    return base64.b64encode(iv + encrypted).decode('utf-8')


def decrypt_message(encoded: str, key: bytes) -> str:
    """
    Decrypt a base64-encoded AES-256 CBC message.
    """
    raw        = base64.b64decode(encoded.encode('utf-8'))
    iv         = raw[:BLOCK_SIZE]
    ciphertext = raw[BLOCK_SIZE:]
    cipher     = AES.new(key, AES.MODE_CBC, iv)
    return unpad(cipher.decrypt(ciphertext), BLOCK_SIZE).decode('utf-8')


# ── Key storage security discussion ──────────────────────────────────────────
"""
SECURE KEY STORAGE – RISKS & BEST PRACTICES
============================================
On Android (or any device), storing AES keys safely is critical:

RISK 1 – Hardcoded keys in source code
  → An attacker who obtains the APK can reverse-engineer the key.
  Mitigation: Never hardcode. Derive from user password (PBKDF2/scrypt).

RISK 2 – Plain-text storage (SharedPreferences, files)
  → Readable on rooted devices or via ADB backup.
  Mitigation: Use Android Keystore System to store keys in secure hardware.

RISK 3 – Memory dumps
  → Keys left in RAM can be extracted.
  Mitigation: Zero out key bytes after use; use SecretKeySpec carefully.

RISK 4 – Key transmission over plain HTTP
  → Man-in-the-middle can intercept.
  Mitigation: Always use TLS; consider ECDH for key exchange.

BEST PRACTICE SUMMARY:
  - Derive keys from user password + random salt with PBKDF2 (≥100 000 iter).
  - Store derived keys in Android Keystore (hardware-backed on modern devices).
  - Use a fresh random IV for every encryption operation (as done here).
  - Rotate keys periodically and on suspected compromise.
"""
