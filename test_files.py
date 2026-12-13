from pathlib import Path

from crypto.rsa import generate_keypair
from crypto.file_handler import encrypt_file, decrypt_file

# Lokasi file
BASE_DIR = Path(__file__).resolve().parent

INPUT_FILE = BASE_DIR / "files" / "pesan.txt"
CIPHER_FILE = BASE_DIR / "output" / "ciphertext.json"
DECRYPT_FILE = BASE_DIR / "output" / "decrypted.txt"


def main():

    print("=== PENGUJIAN RSA FILE ===")

    # Generate key pair
    print("\n1. Generate RSA Key Pair")

    key = generate_keypair(1024)

    print("Key pair berhasil dibuat.")

    # Enkripsi file
    print("\n2. Enkripsi File")

    total_blocks = encrypt_file(INPUT_FILE, CIPHER_FILE, key)

    print(f"Jumlah blok: {total_blocks}")

    # Dekripsi file
    print("\n3. Dekripsi File")

    decrypt_file(CIPHER_FILE, DECRYPT_FILE, key)

    print("File berhasil didekripsi.")

    # Verifikasi hasil
    original = INPUT_FILE.read_bytes()
    decrypted = DECRYPT_FILE.read_bytes()

    print("\n4. Verifikasi")

    if original == decrypted:
        print("BERHASIL: Isi file sama persis.")
    else:
        print("GAGAL: Isi file berbeda.")


if __name__ == "__main__":
    main()
