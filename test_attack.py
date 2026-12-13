from crypto.rsa import generate_keypair
from crypto.attack import broadcast_attack


def test_broadcast_attack():
    pesan = "Belajar Kriptografi RSA"

    # Ubah pesan menjadi integer.
    message = int.from_bytes(pesan.encode("utf-8"), "big")

    ciphertexts = []
    moduli = []

    # Buat 3 pasangan kunci dengan e = 3.
    for i in range(3):
        key = generate_keypair(512, e=3)

        # Enkripsi pesan menggunakan public key.
        ciphertext = pow(message, key["e"], key["n"])

        ciphertexts.append(ciphertext)
        moduli.append(key["n"])

    # Pastikan kondisi matematis serangan terpenuhi.
    if message**3 >= moduli[0] * moduli[1] * moduli[2]:
        raise ValueError("Pesan terlalu besar untuk eksperimen ini.")

    print("=== RSA BROADCAST ATTACK ===")
    print("Pesan asli:", pesan)
    print("Jumlah penerima:", len(ciphertexts))
    print("Public exponent: 3")

    # Jalankan serangan tanpa private key.
    recovered = broadcast_attack(ciphertexts, moduli)

    # Ubah integer kembali menjadi teks.
    byte_length = (recovered.bit_length() + 7) // 8
    recovered_message = recovered.to_bytes(byte_length, "big")
    recovered_text = recovered_message.decode("utf-8")

    print("Pesan hasil serangan:", recovered_text)

    if recovered_text == pesan:
        print("STATUS: SERANGAN BERHASIL")
    else:
        print("STATUS: SERANGAN GAGAL")


if __name__ == "__main__":
    test_broadcast_attack()
