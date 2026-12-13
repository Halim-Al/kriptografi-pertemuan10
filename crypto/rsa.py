from Crypto.Util.number import getPrime
from math import gcd

E_STD = 65537
UKURAN = [512, 1024, 2048]


def generate_keypair(bits, e=E_STD):
    while True:
        p = getPrime(bits // 2)
        q = getPrime(bits // 2)

        n = p * q
        phi = (p - 1) * (q - 1)

        if p != q and gcd(e, phi) == 1:
            d = pow(e, -1, phi)

            return {"p": p, "q": q, "n": n, "phi": phi, "e": e, "d": d}


def encrypt(text: str, key: dict) -> list:
    data = text.encode("utf-8")
    size = (key["n"].bit_length() - 1) // 8 - 1

    blocks = []

    for i in range(0, max(len(data), 1), size):
        m = int.from_bytes(b"\x01" + data[i : i + size], "big")

        c = pow(m, key["e"], key["n"])

        blocks.append({"m": m, "c": c})

    return blocks


def decrypt(blocks: list, key: dict) -> str:
    data = b""

    for block in blocks:
        m = pow(block["c"], key["d"], key["n"])

        data += m.to_bytes((m.bit_length() + 7) // 8, "big")[1:]

    return data.decode("utf-8", "replace")
