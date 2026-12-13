from math import gcd


def chinese_remainder(ciphertexts, moduli):
    """
    Menggabungkan beberapa ciphertext menggunakan
    Chinese Remainder Theorem (CRT).
    """
    if len(ciphertexts) != 3 or len(moduli) != 3:
        raise ValueError("Diperlukan tepat 3 ciphertext dan 3 modulus.")

    # Pastikan semua modulus saling relatif prima.
    for i in range(len(moduli)):
        for j in range(i + 1, len(moduli)):
            if gcd(moduli[i], moduli[j]) != 1:
                raise ValueError("Modulus harus saling relatif prima.")

    N = moduli[0] * moduli[1] * moduli[2]
    result = 0

    for c, n in zip(ciphertexts, moduli):
        partial = N // n
        inverse = pow(partial, -1, n)
        result += c * partial * inverse

    return result % N


def integer_cube_root(number):
    """
    Menghitung akar pangkat tiga bilangan bulat
    tanpa menggunakan floating point.
    """
    if number < 0:
        raise ValueError("Bilangan tidak boleh negatif.")

    low = 0
    high = number + 1

    while low < high:
        mid = (low + high) // 2

        if mid**3 < number:
            low = mid + 1
        else:
            high = mid

    return low


def broadcast_attack(ciphertexts, moduli):
    """
    Melakukan RSA Broadcast Attack dengan e = 3.
    Mengembalikan integer pesan asli.
    """
    combined = chinese_remainder(ciphertexts, moduli)

    message = integer_cube_root(combined)

    # Pastikan hasil benar-benar merupakan akar kubik eksak.
    if message**3 != combined:
        raise ValueError(
            "Serangan gagal: hasil bukan kubik sempurna. "
            "Pastikan pesan dan kondisi serangan sesuai."
        )

    return message
