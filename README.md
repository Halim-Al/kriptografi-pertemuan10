# RSA Cryptography Project

Implementasi algoritma kriptografi RSA menggunakan Python dan Flask. Proyek ini dibuat sebagai demonstrasi pembelajaran kriptografi, mencakup proses pembentukan kunci, enkripsi, dekripsi, pengolahan file TXT, serta simulasi serangan RSA Broadcast Attack.

## 1. Fitur

Proyek ini memiliki beberapa fitur utama:

- Pembangkitan pasangan kunci RSA (Public Key dan Private Key).
- Enkripsi dan dekripsi pesan teks.
- Pilihan ukuran kunci RSA: 512, 1024, dan 2048 bit.
- Enkripsi file TXT dan penyimpanan ciphertext dalam format JSON.
- Dekripsi ciphertext JSON menjadi file TXT.
- Demonstrasi RSA Broadcast Attack menggunakan exponent `e = 3`.
- Antarmuka web menggunakan Flask.

## 2. Teknologi yang Digunakan

- Python
- Flask
- PyCryptodome
- HTML dan CSS
- JavaScript
- Git dan GitHub

## 3. Struktur Proyek

```text
kriptografi-pertemuan-10/
├── crypto/
│   ├── __init__.py
│   ├── rsa.py
│   ├── file_handler.py
│   └── attack.py
├── templates/
│   ├── index.html
│   └── attack.html
├── files/
│   └── pesan.txt
├── output/
│   └── .gitkeep
├── app.py
├── test_files.py
├── test_attack.py
├── requirement.txt
├── .gitignore
└── README.md
```

### Penjelasan direktori dan file

| File/Folder | Fungsi |
|---|---|
| `crypto/rsa.py` | Implementasi pembangkitan kunci, enkripsi, dan dekripsi RSA. |
| `crypto/file_handler.py` | Menangani enkripsi dan dekripsi file. |
| `crypto/attack.py` | Implementasi RSA Broadcast Attack. |
| `templates/` | Menyimpan halaman antarmuka Flask. |
| `files/` | Menyimpan file TXT yang akan diuji. |
| `output/` | Menyimpan hasil enkripsi dan dekripsi file. |
| `app.py` | Menjalankan aplikasi web Flask. |
| `test_files.py` | Menguji proses enkripsi dan dekripsi file. |
| `test_attack.py` | Menguji keberhasilan RSA Broadcast Attack. |

## 4. Persyaratan

Sebelum menjalankan proyek, pastikan komputer sudah memiliki:

- Python 3
- pip
- Git (opsional, jika mengunduh menggunakan Git)

## 5. Instalasi

### A. Clone repository

```bash
git clone https://github.com/USERNAME/kriptografi-pertemuan-10.git
```

Ganti `USERNAME` dengan username GitHub pemilik repository.

Masuk ke direktori proyek:

```bash
cd kriptografi-pertemuan-10
```

### B. Membuat virtual environment

Windows PowerShell:

```powershell
py -m venv .venv
```

### C. Mengaktifkan virtual environment

```powershell
.venv\Scripts\activate
```

### D. Menginstal dependensi

```powershell
pip install -r requirement.txt
```

## 6. Menjalankan Aplikasi

Setelah dependensi berhasil diinstal, jalankan:

```powershell
py app.py
```

Buka alamat lokal Flask yang ditampilkan di terminal. Secara default, Flask biasanya menggunakan:

```text
http://127.0.0.1:5000
```

Aplikasi menyediakan dua halaman utama:

- `/` — halaman demonstrasi enkripsi dan dekripsi RSA.
- `/attack` — halaman demonstrasi RSA Broadcast Attack.

## 7. Pengujian

Proyek menyediakan dua file pengujian untuk memeriksa fungsi utama.

### A. Pengujian enkripsi dan dekripsi file

```powershell
py test_files.py
```

Pengujian ini memeriksa apakah file TXT berhasil dienkripsi dan kemudian dikembalikan menjadi teks asli.

Hasil pengujian menggunakan file di direktori `files/` dan menyimpan hasil di direktori `output/`.

File hasil:
- `ciphertext.json` — hasil enkripsi.
- `decrypted.txt` — hasil dekripsi.

### B. Pengujian RSA Broadcast Attack

```powershell
py test_attack.py
```

Pengujian ini memeriksa apakah pesan asli dapat ditemukan kembali melalui RSA Broadcast Attack tanpa menggunakan private key.

## 8. Penjelasan RSA Broadcast Attack

RSA Broadcast Attack merupakan serangan yang dapat terjadi pada penggunaan RSA dengan exponent kecil, seperti `e = 3`, apabila pesan yang sama dienkripsi kepada tiga penerima menggunakan modulus berbeda dan tanpa padding yang aman.

Serangan ini memanfaatkan:

1. Tiga ciphertext dari pesan yang sama.
2. Tiga modulus RSA yang berbeda dan saling relatif prima.
3. Chinese Remainder Theorem (CRT) untuk menggabungkan ciphertext.
4. Integer Cube Root untuk memperoleh kembali pesan asli.

Serangan berhasil apabila kondisi matematis yang diperlukan terpenuhi, khususnya:

```text
m^3 < n1 * n2 * n3
```

Dengan kondisi tersebut, hasil CRT dapat merekonstruksi nilai kubik pesan secara utuh sehingga akar pangkat tiganya menghasilkan pesan asli.

## 9. Catatan Keamanan

Proyek ini dibuat untuk tujuan pembelajaran dan demonstrasi konsep kriptografi.

Implementasi RSA di dalam proyek ini menggunakan pendekatan textbook RSA dengan pemrosesan blok sederhana, bukan skema padding aman seperti RSA-OAEP.

Oleh karena itu:

- Jangan gunakan implementasi ini untuk melindungi data sensitif.
- RSA 512 bit dan 1024 bit tidak direkomendasikan untuk keamanan modern.
- Penggunaan RSA dengan exponent kecil tanpa padding yang tepat dapat menimbulkan kerentanan.
- Untuk aplikasi nyata, gunakan library kriptografi yang telah menerapkan standar keamanan modern.

## 10. Tujuan Pembelajaran

Melalui proyek ini, pengguna diharapkan memahami:

- Konsep dasar kriptografi asimetris.
- Mekanisme pembentukan public key dan private key RSA.
- Proses enkripsi dan dekripsi menggunakan operasi modular.
- Konversi data teks menjadi bilangan integer.
- Pengolahan file menggunakan Python.
- Implementasi aplikasi web menggunakan Flask.
- Konsep Chinese Remainder Theorem.
- Cara kerja RSA Broadcast Attack dan kelemahan penggunaan RSA tanpa padding yang aman.

---

**Educational Project — Cryptography Assignment**