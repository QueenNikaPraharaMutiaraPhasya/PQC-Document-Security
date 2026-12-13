
import oqs
import hashlib

ALGORITHM = "ML-DSA-44"

# Ukuran parameter ML-DSA-44 berdasarkan FIPS 204
PUBLIC_KEY_SIZE = 1312
PRIVATE_KEY_SIZE = 2560
SIGNATURE_SIZE = 2420


def generate_keypair():
    """Menghasilkan pasangan public key dan private key."""
    with oqs.Signature(ALGORITHM) as signer:
        public_key = signer.generate_keypair()
        private_key = signer.export_secret_key()

    return public_key, private_key


def sign_document(document: bytes, private_key: bytes):
    """Membuat tanda tangan digital untuk dokumen."""

    if not isinstance(document, bytes) or len(document) == 0:
        raise ValueError("Dokumen harus berupa bytes dan tidak boleh kosong.")

    if not isinstance(private_key, bytes):
        raise ValueError("Private key harus berupa bytes.")

    if len(private_key) != PRIVATE_KEY_SIZE:
        raise ValueError("Ukuran private key tidak valid.")

    try:
        with oqs.Signature(ALGORITHM, private_key) as signer:
            signature = signer.sign(document)

        return signature

    except Exception as error:
        raise ValueError("Proses signing gagal.") from error


def verify_document(document: bytes, signature: bytes, public_key: bytes):
    """Memverifikasi tanda tangan digital."""

    if not isinstance(document, bytes) or len(document) == 0:
        return False

    if not isinstance(signature, bytes) or len(signature) != SIGNATURE_SIZE:
        return False

    if not isinstance(public_key, bytes) or len(public_key) != PUBLIC_KEY_SIZE:
        return False

    try:
        with oqs.Signature(ALGORITHM) as verifier:
            return verifier.verify(document, signature, public_key)

    except Exception:
        return False


def get_fingerprint(document: bytes):
    """Menghasilkan fingerprint SHA-256 dokumen."""

    if not isinstance(document, bytes):
        raise ValueError("Dokumen harus berupa bytes.")

    return hashlib.sha256(document).hexdigest()
