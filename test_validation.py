
from crypto_service import (
    generate_keypair,
    sign_document,
    verify_document
)

print("=== VALIDATION TEST ML-DSA-44 ===")

public_key, private_key = generate_keypair()

document = b"Dokumen pengujian ML-DSA-44."
signature = sign_document(document, private_key)

# Test 1: Dokumen kosong
test_1 = verify_document(b"", signature, public_key)

# Test 2: Signature kosong
test_2 = verify_document(document, b"", public_key)

# Test 3: Public key kosong
test_3 = verify_document(document, signature, b"")

# Test 4: Public key dengan ukuran salah
test_4 = verify_document(document, signature, b"public-key-salah")

# Test 5: Signing dokumen kosong harus ditolak
try:
    sign_document(b"", private_key)
    test_5 = False
except ValueError:
    test_5 = True

# Test 6: Signing dengan private key yang salah harus ditolak
try:
    sign_document(document, b"private-key-salah")
    test_6 = False
except ValueError:
    test_6 = True

results = {
    "Dokumen kosong ditolak": test_1 is False,
    "Signature kosong ditolak": test_2 is False,
    "Public key kosong ditolak": test_3 is False,
    "Ukuran public key salah ditolak": test_4 is False,
    "Signing dokumen kosong ditolak": test_5,
    "Private key salah ditolak": test_6
}

for name, result in results.items():
    print(f"{name}: {'PASS' if result else 'FAIL'}")

print("\nHASIL AKHIR:",
      "ALL VALIDATION TESTS PASSED"
      if all(results.values())
      else "TEST FAILED")
