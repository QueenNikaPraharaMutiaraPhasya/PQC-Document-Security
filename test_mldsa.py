
import oqs

ALGORITHM = "ML-DSA-44"

# Contoh dokumen yang akan ditandatangani
document = b"Ini adalah dokumen digital untuk pengujian ML-DSA."

print("=== PENGUJIAN ML-DSA-44 ===")

# 1. Membuat pasangan kunci
with oqs.Signature(ALGORITHM) as signer:
    public_key = signer.generate_keypair()
    secret_key = signer.export_secret_key()

    print("1. Key generation: BERHASIL")
    print("   Public key:", len(public_key), "bytes")
    print("   Private key:", len(secret_key), "bytes")

    # 2. Membuat tanda tangan digital
    signature = signer.sign(document)

    print("2. Digital signing: BERHASIL")
    print("   Signature:", len(signature), "bytes")

    # 3. Verifikasi dokumen asli
    valid_original = signer.verify(
        document, signature, public_key
    )

    print("3. Verifikasi dokumen asli:", valid_original)

    # 4. Verifikasi dokumen yang telah diubah
    tampered_document = document + b" Dokumen telah diubah."

    valid_tampered = signer.verify(
        tampered_document, signature, public_key
    )

    print("4. Verifikasi dokumen diubah:", valid_tampered)

print("\n=== HASIL PENGUJIAN ===")

if valid_original and not valid_tampered:
    print("LULUS: ML-DSA-44 bekerja sesuai pengujian.")
else:
    print("GAGAL: Periksa kembali hasil pengujian.")
