
import hashlib
import inspect
import oqs

print("oqs python binding version:", oqs.oqs_python_version())
print("native liboqs version     :", oqs.oqs_version())
print("sign() signature          :", inspect.signature(oqs.Signature.sign))

msg = b"Dokumen benchmark ML-DSA-44 untuk pengujian performa."

with oqs.Signature("ML-DSA-44") as signer:
    details = signer.details

    print(
        "sig_with_ctx_support      :",
        details.get("sig_with_ctx_support")
    )

    print(
        "sizes pk/sk/sig           :",
        details["length_public_key"],
        details["length_secret_key"],
        details["length_signature"]
    )

    public_key = signer.generate_keypair()

    signatures = [signer.sign(msg) for _ in range(5)]

    unique_count = len({
        hashlib.sha256(signature).hexdigest()
        for signature in signatures
    })

    print(
        "5x sign() same msg -> unique signatures:",
        unique_count,
        "(5 = randomized behavior, 1 = deterministic behavior)"
    )

    print(
        "all verify via verify():",
        all(signer.verify(msg, sig, public_key) for sig in signatures)
    )

    # Periksa tanda tangan dengan context kosong
    signature_ctx_empty = signer.sign_with_ctx_str(msg, b"")

    print(
        "sign_with_ctx_str(empty ctx) verifies via verify():",
        signer.verify(msg, signature_ctx_empty, public_key)
    )

    print(
        "sign() sig verifies via verify_with_ctx_str(empty ctx):",
        signer.verify_with_ctx_str(msg, signatures[0], b"", public_key)
    )

    # Periksa context tidak kosong
    signature_ctx_a = signer.sign_with_ctx_str(msg, b"ctx-A")

    print(
        "ctx='ctx-A' sig verifies via plain verify():",
        signer.verify(msg, signature_ctx_a, public_key),
        "(False expected)"
    )

    print(
        "ctx='ctx-A' sig verifies via verify_with_ctx_str('ctx-A'):",
        signer.verify_with_ctx_str(
            msg, signature_ctx_a, b"ctx-A", public_key
        )
    )

    print(
        "sign() sig verifies with ctx='ctx-A' (should be False):",
        signer.verify_with_ctx_str(
            msg, signatures[0], b"ctx-A", public_key
        )
    )
