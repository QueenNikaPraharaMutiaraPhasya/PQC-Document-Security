
import time
import statistics

from crypto_service import (
    generate_keypair,
    sign_document,
    verify_document
)

# Konfigurasi eksperimen
ITERATIONS = 30
WARMUP = 3

document = b"Dokumen benchmark ML-DSA-44 untuk pengujian performa."

print("=== ML-DSA-44 PERFORMANCE BENCHMARK ===")
print(f"Warmup: {WARMUP} kali")
print(f"Pengulangan pengukuran: {ITERATIONS} kali")

# Persiapan kunci dan signature untuk pengujian
public_key, private_key = generate_keypair()
signature = sign_document(document, private_key)

# Pastikan data pengujian valid
assert verify_document(document, signature, public_key)


def measure(operation, iterations):
    times = []

    for _ in range(iterations):
        start = time.perf_counter_ns()

        operation()

        end = time.perf_counter_ns()

        elapsed_ms = (end - start) / 1_000_000
        times.append(elapsed_ms)

    return times


# Warmup untuk mengurangi pengaruh inisialisasi awal
for _ in range(WARMUP):
    generate_keypair()
    sign_document(document, private_key)
    verify_document(document, signature, public_key)


# Pengukuran
keygen_times = measure(generate_keypair, ITERATIONS)

sign_times = measure(
    lambda: sign_document(document, private_key),
    ITERATIONS
)

verify_times = measure(
    lambda: verify_document(document, signature, public_key),
    ITERATIONS
)


def show_results(name, times):
    print(f"\n{name}")
    print(f"Mean   : {statistics.mean(times):.4f} ms")
    print(f"Median : {statistics.median(times):.4f} ms")
    print(
        f"P95    : "
        f"{statistics.quantiles(times, n=20)[18]:.4f} ms"
    )
    print(f"Std Dev: {statistics.stdev(times):.4f} ms")
    print(f"Min    : {min(times):.4f} ms")
    print(f"Max    : {max(times):.4f} ms")


show_results("KEY GENERATION", keygen_times)
show_results("DIGITAL SIGNING", sign_times)
show_results("SIGNATURE VERIFICATION", verify_times)

print("\n=== KEY AND SIGNATURE SIZE ===")
print(f"Public Key : {len(public_key)} bytes")
print(f"Private Key: {len(private_key)} bytes")
print(f"Signature  : {len(signature)} bytes")

print("\nBENCHMARK COMPLETED")
