import json

from crypto.rsa import encrypt, decrypt


def encrypt_file(input_path, output_path, key):
    with open(input_path, "r", encoding="utf-8") as file:
        plaintext = file.read()

    blocks = encrypt(plaintext, key)

    ciphertext = [{"c": str(block["c"])} for block in blocks]

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(ciphertext, file, indent=4)

    print("File berhasil dienkripsi!")
    return len(blocks)


def decrypt_file(input_path, output_path, key):
    with open(input_path, "r", encoding="utf-8") as file:
        ciphertext = json.load(file)

    blocks = [{"m": 0, "c": int(block["c"])} for block in ciphertext]

    plaintext = decrypt(blocks, key)

    with open(output_path, "w", encoding="utf-8") as file:
        file.write(plaintext)

    print("File berhasil didekripsi!")
