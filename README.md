# UTS KRIPTOGRAFI
# 🔐 UTS Kriptografi - Perbandingan AES & RSA

Repository ini berisi implementasi dan pengujian algoritma kriptografi menggunakan bahasa pemrograman Python. Proyek ini dibuat untuk memenuhi tugas Ujian Tengah Semester (UTS) mata kuliah Kriptografi.

## 📝 Deskripsi Tugas
Program ini dibuat untuk membandingkan performa dua metode kriptografi utama:
1. **Kriptografi Simetris:** Menggunakan standar AES via library *Fernet*.
2. **Kriptografi Asimetris:** Menggunakan standar RSA dengan ukuran kunci 2048-bit.

Pengujian dalam *source code* ini secara otomatis mengukur dan membandingkan tiga parameter utama:
- **Kecepatan Proses:** Waktu komputasi yang dibutuhkan untuk enkripsi dan dekripsi (dalam satuan detik).
- **Ukuran Ciphertext:** Perbandingan besar ukuran data setelah dienkripsi (dalam satuan *bytes*).
- **Tingkat Keamanan Dasar:** Visualisasi bentuk kunci rahasia (*secret key* vs *public/private key*).

## 🛠️ Persyaratan Sistem (Requirements)
Untuk menjalankan program ini secara lokal, pastikan perangkat Anda sudah terinstal:
- Python 3.x
- Library `cryptography`

Cara instalasi library:
```bash
pip install cryptography
