import time
import binascii
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes, serialization

def main():
    # 1. Persiapan Plaintext
    plaintext = b"Rahasia: Kunci AES disimpan aman, Kunci RSA dibagikan!"
    print("=" * 70)
    print(f"1. INPUT DATA (PLAINTEXT)")
    print("=" * 70)
    print(f"Plaintext Teks : {plaintext.decode('utf-8')}")
    print(f"Plaintext Hex  : {binascii.hexlify(plaintext).decode('utf-8')}")
    print(f"Ukuran Data    : {len(plaintext)} bytes\n")

    # =========================================================================
    # 2. IMPLEMENTASI KRIPTOGRAFI SIMETRIS (AES / FERNET)
    # =========================================================================
    print("=" * 70)
    print("2. PROSES KRIPTOGRAFI SIMETRIS (AES / FERNET)")
    print("=" * 70)
    
    # Pembangkitan Kunci
    key_fernet = Fernet.generate_key()
    print(f"[+] Kunci Simetris Berhasil Dibuat (Base64): {key_fernet.decode('utf-8')}")
    f = Fernet(key_fernet)

    # Proses Enkripsi
    start_enc_sim = time.perf_counter()
    ciphertext_fernet = f.encrypt(plaintext)
    end_enc_sim = time.perf_counter()
    waktu_enc_sim = end_enc_sim - start_enc_sim

    print(f"[+] Proses Enkripsi Selesai.")
    print(f"    - Ciphertext (Base64): {ciphertext_fernet.decode('utf-8')}")
    print(f"    - Ukuran Ciphertext  : {len(ciphertext_fernet)} bytes")
    print(f"    - Kecepatan Enkripsi : {waktu_enc_sim:.6f} detik")

    # Proses Dekripsi
    start_dec_sim = time.perf_counter()
    decrypted_fernet = f.decrypt(ciphertext_fernet)
    end_dec_sim = time.perf_counter()
    waktu_dec_sim = end_dec_sim - start_dec_sim

    print(f"[+] Proses Dekripsi Selesai.")
    print(f"    - Hasil Dekripsi     : {decrypted_fernet.decode('utf-8')}")
    print(f"    - Kecepatan Dekripsi : {waktu_dec_sim:.6f} detik\n")

    # =========================================================================
    # 3. IMPLEMENTASI KRIPTOGRAFI ASIMETRIS (RSA 2048-BIT)
    # =========================================================================
    print("=" * 70)
    print("3. PROSES KRIPTOGRAFI ASIMETRIS (RSA 2048-BIT)")
    print("=" * 70)
    
    # Pembangkitan Kunci (Private & Public)
    private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    public_key = private_key.public_key()
    
    # Mengambil potongan text kunci privat untuk demonstrasi visual
    pem_private = private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption()
    ).decode('utf-8').split('\n')
    
    print(f"[+] Pasangan Kunci RSA Berhasil Dibuat.")
    print(f"    - Private Key (Potongan): {pem_private[1]}... (Sangat Panjang)")
    
    # Proses Enkripsi (Menggunakan Public Key)
    start_enc_asim = time.perf_counter()
    ciphertext_rsa = public_key.encrypt(
        plaintext,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    end_enc_asim = time.perf_counter()
    waktu_enc_asim = end_enc_asim - start_enc_asim

    ciphertext_rsa_hex = binascii.hexlify(ciphertext_rsa).decode('utf-8')
    print(f"[+] Proses Enkripsi Selesai (Menggunakan Public Key).")
    # Tampilkan hanya 60 karakter pertama dan terakhir agar rapi di terminal
    print(f"    - Ciphertext (Hex)   : {ciphertext_rsa_hex[:60]}...[truncated]...{ciphertext_rsa_hex[-60:]}")
    print(f"    - Ukuran Ciphertext  : {len(ciphertext_rsa)} bytes")
    print(f"    - Kecepatan Enkripsi : {waktu_enc_asim:.6f} detik")

    # Proses Dekripsi (Menggunakan Private Key)
    start_dec_asim = time.perf_counter()
    decrypted_rsa = private_key.decrypt(
        ciphertext_rsa,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    end_dec_asim = time.perf_counter()
    waktu_dec_asim = end_dec_asim - start_dec_asim

    print(f"[+] Proses Dekripsi Selesai (Menggunakan Private Key).")
    print(f"    - Hasil Dekripsi     : {decrypted_rsa.decode('utf-8')}")
    print(f"    - Kecepatan Dekripsi : {waktu_dec_asim:.6f} detik\n")

if __name__ == "__main__":
    main()