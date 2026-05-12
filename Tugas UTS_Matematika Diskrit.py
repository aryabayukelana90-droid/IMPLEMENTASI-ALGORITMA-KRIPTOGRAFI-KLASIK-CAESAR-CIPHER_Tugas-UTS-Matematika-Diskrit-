# ============================================
# PROGRAM KRIPTOGRAFI - CAESAR CIPHER
# ============================================

def caesar_encrypt_detail(teks, shift):
    print("\n" + "="*60)
    print("PROGRAM ENKRIPSI CAESAR CIPHER")
    print("="*60)
    print(f"Plaintext     : {teks}")
    print(f"Key (shift)   : {shift}")
    print("="*60)
    
    hasil_enkripsi = ""
    
    for huruf in teks:
        if huruf.isalpha():
            if huruf.isupper():
                angka_awal = ord(huruf) - ord('A')
            else:
                angka_awal = ord(huruf) - ord('a')
            
            print(f"\n--- Memproses huruf: '{huruf}' ---")
            print(f"  Step 1: '{huruf}' → angka {angka_awal}")
            
            angka_shift = angka_awal + shift
            print(f"  Step 2: {angka_awal} + {shift} = {angka_shift}")
            
            angka_modulo = angka_shift % 26
            print(f"  Step 3: {angka_shift} mod 26 = {angka_modulo}")
            
            if huruf.isupper():
                huruf_baru = chr(angka_modulo + ord('A'))
            else:
                huruf_baru = chr(angka_modulo + ord('a'))
            print(f"  Step 4: angka {angka_modulo} → huruf '{huruf_baru}'")
            
            hasil_enkripsi += huruf_baru
        else:
            print(f"\n--- '{huruf}' bukan huruf, tidak diubah ---")
            hasil_enkripsi += huruf
    
    print("\n" + "="*60)
    print(f"CIPHERTEXT     : {hasil_enkripsi}")
    print("="*60)
    return hasil_enkripsi


def caesar_decrypt_detail(teks, shift):
    print("\n" + "="*60)
    print("PROGRAM DEKRIPSI CAESAR CIPHER")
    print("="*60)
    print(f"Ciphertext     : {teks}")
    print(f"Key (shift)    : {shift}")
    print("="*60)
    
    hasil_dekripsi = ""
    
    for huruf in teks:
        if huruf.isalpha():
            if huruf.isupper():
                angka_awal = ord(huruf) - ord('A')
            else:
                angka_awal = ord(huruf) - ord('a')
            
            print(f"\n--- Memproses huruf: '{huruf}' ---")
            print(f"  Step 1: '{huruf}' → angka {angka_awal}")
            
            # Dekripsi: kurangi shift
            angka_shift = angka_awal - shift
            print(f"  Step 2: {angka_awal} - {shift} = {angka_shift}")
            
            angka_modulo = angka_shift % 26
            print(f"  Step 3: {angka_shift} mod 26 = {angka_modulo}")
            
            if huruf.isupper():
                huruf_baru = chr(angka_modulo + ord('A'))
            else:
                huruf_baru = chr(angka_modulo + ord('a'))
            print(f"  Step 4: angka {angka_modulo} → huruf '{huruf_baru}'")
            
            hasil_dekripsi += huruf_baru
        else:
            print(f"\n--- '{huruf}' bukan huruf, tidak diubah ---")
            hasil_dekripsi += huruf
    
    print("\n" + "="*60)
    print(f"HASIL DEKRIPSI (Plaintext): {hasil_dekripsi}")
    print("="*60)
    return hasil_dekripsi


# ========== PROGRAM UTAMA ==========
print("\n" + "="*60)
print("  C A E S A R   C I P H E R")
print("="*60)
print("Alur lengkap: Plaintext → Key → Enkripsi → Ciphertext → Dekripsi → Plaintext")
print("="*60)

# Input
plaintext = input("\nMasukkan Plaintext: ")
shift = int(input("Masukkan Key (nilai shift 1-25): "))

# Validasi shift
if shift < 1 or shift > 25:
    print("Nilai shift harus antara 1-25! Menggunakan shift = 3 sebagai default.")
    shift = 3

# ALUR LENGKAP
print("\n" + "▶"*30 + " ENKRIPSI " + "◀"*30)
ciphertext = caesar_encrypt_detail(plaintext, shift)

print("\n" + "▶"*30 + " DEKRIPSI " + "◀"*30)
hasil_plaintext = caesar_decrypt_detail(ciphertext, shift)

# Verifikasi
print("\n" + "="*60)
print("V E R I F I K A S I")
print("="*60)
print(f"Plaintext awal   : {plaintext}")
print(f"Ciphertext       : {ciphertext}")
print(f"Hasil Dekripsi   : {hasil_plaintext}")

if plaintext == hasil_plaintext:
    print("\n✅ SUKSES! Plaintext awal sama dengan hasil dekripsi.")
else:
    print("\n❌ GAGAL! Ada kesalahan dalam proses.")
print("="*60)