
import oqs
import hashlib

from test_crypto_service import PRIVATE_KEY_SIZE

# Algoritma yang digunakan
ALGORITHM = "ML-DSA-44"


def generate_keypair():
    """
    Membuat pasangan public key dan private key.
    """
    with oqs.Signature(ALGORITHM) as signer:
        public_key = signer.generate_keypair()
        private_key = signer.export_secret_key()

    return public_key, private_key



def sign_document(document: bytes, private_key: bytes):
    """
    Membuat tanda tangan digital dari dokumen
    menggunakan private key.
    """

    # Validasi dokumen
    if not isinstance(document, bytes) or len(document) == 0:
        raise ValueError("Dokumen tidak boleh kosong.")

    # Validasi private key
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


def verify_document(
    document: bytes,
    signature: bytes,
    public_key: bytes
):
    """
    Memverifikasi tanda tangan digital menggunakan
    public key.
    """
    try:
        with oqs.Signature(ALGORITHM) as verifier:
            result = verifier.verify(
                document,
                signature,
                public_key
            )

        return result

    except Exception:
        return False


def get_fingerprint(document: bytes):
    """
    Menghasilkan fingerprint SHA-256 dokumen.
    Digunakan sebagai informasi tambahan,
    bukan sebagai pengganti ML-DSA.
    """
    fingerprint = hashlib.sha256(document).hexdigest()

    return fingerprint
