from flask import Flask, render_template, request

from crypto.rsa import generate_keypair, encrypt, decrypt, UKURAN
from crypto.attack import broadcast_attack

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None
    pesan = ""
    bits = 1024

    if request.method == "POST":
        pesan = request.form.get("pesan", "")

        try:
            bits = int(request.form.get("bits", 1024))

            if bits not in UKURAN:
                raise ValueError("Ukuran key tidak didukung.")

            if not pesan:
                raise ValueError("Pesan tidak boleh kosong.")

            key = generate_keypair(bits)
            blocks = encrypt(pesan, key)
            decrypted = decrypt(blocks, key)

            result = {"key": key, "blocks": blocks, "decrypted": decrypted}

        except (ValueError, TypeError) as e:
            error = str(e)

    return render_template(
        "index.html", pesan=pesan, bits=bits, ukuran=UKURAN, result=result, error=error
    )


@app.route("/attack", methods=["GET", "POST"])
def attack():
    result = None
    error = None
    pesan = ""

    if request.method == "POST":
        pesan = request.form.get("pesan", "")

        try:
            if not pesan:
                raise ValueError("Pesan tidak boleh kosong.")

            # Ubah pesan menjadi integer.
            message = int.from_bytes(pesan.encode("utf-8"), "big")

            ciphertexts = []
            moduli = []
            key_data = []

            # Buat tiga pasangan kunci RSA dengan e = 3.
            for _ in range(3):
                key = generate_keypair(512, e=3)

                ciphertext = pow(message, 3, key["n"])

                ciphertexts.append(ciphertext)
                moduli.append(key["n"])

                key_data.append(
                    {"n": key["n"], "e": key["e"], "ciphertext": ciphertext}
                )

            # Periksa kondisi Broadcast Attack.
            if message**3 >= (moduli[0] * moduli[1] * moduli[2]):
                raise ValueError("Pesan terlalu besar untuk eksperimen ini.")

            # Jalankan serangan tanpa private key.
            recovered = broadcast_attack(ciphertexts, moduli)

            byte_length = (recovered.bit_length() + 7) // 8
            recovered_bytes = recovered.to_bytes(byte_length, "big")
            recovered_text = recovered_bytes.decode("utf-8")

            result = {
                "keys": key_data,
                "recovered": recovered_text,
                "success": recovered_text == pesan,
            }

        except (ValueError, TypeError) as e:
            error = str(e)

    return render_template("attack.html", pesan=pesan, result=result, error=error)


if __name__ == "__main__":
    app.run(debug=True, port=5001)
