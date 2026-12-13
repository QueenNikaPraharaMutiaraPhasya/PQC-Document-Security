
import csv
import statistics
import time

from crypto_service import (
    generate_keypair,
    sign_document,
    verify_document,
)

# Konfigurasi eksperimen
WARMUP = 3
ITERATIONS = 30

DOCUMENT_SIZES = {
    "1 KB": 1024,
    "100 KB": 100 * 1024,
    "1 MB": 1024 * 1024,
}

CSV_FILE = "benchmark_document_sizes.csv"


def measure_time(function):
    """Mengukur waktu eksekusi fungsi dalam milidetik."""
    start = time.perf_counter_ns()
    function()
    end = time.perf_counter_ns()

    return (end - start) / 1_000_000


def get_statistics(times):
    """Menghitung statistik hasil pengukuran."""
    return {
        "mean": statistics.mean(times),
        "median": statistics.median(times),
        "p95": statistics.quantiles(times, n=20)[18],
        "std_dev": statistics.stdev(times),
        "min": min(times),
        "max": max(times),
    }


def main():
    print("=== ML-DSA-44 DOCUMENT SIZE BENCHMARK ===")
    print(f"Warmup: {WARMUP} kali")
    print(f"Pengulangan: {ITERATIONS} kali")

    # Key generation dilakukan terpisah karena tidak bergantung
    # pada ukuran dokumen.
    print("\nMembuat key pair...")
    public_key, private_key = generate_keypair()
    print("Key pair berhasil dibuat.")

    raw_results = []
    summary_results = []

    for size_label, size_bytes in DOCUMENT_SIZES.items():
        print(f"\nMengukur dokumen: {size_label} ({size_bytes} bytes)")

        # Membuat data dokumen sintetis dengan ukuran tertentu.
        document = b"A" * size_bytes

        # Siapkan signature untuk pengujian verification.
        signature = sign_document(document, private_key)

        if not verify_document(document, signature, public_key):
            raise RuntimeError("Validasi awal signature gagal.")

        # Warm-up signing dan verification.
        for _ in range(WARMUP):
            sign_document(document, private_key)
            verify_document(document, signature, public_key)

        signing_times = []
        verification_times = []

        # Pengukuran berulang.
        for iteration in range(1, ITERATIONS + 1):
            signing_time = measure_time(
                lambda: sign_document(document, private_key)
            )

            verification_time = measure_time(
                lambda: verify_document(document, signature, public_key)
            )

            signing_times.append(signing_time)
            verification_times.append(verification_time)

            raw_results.append({
                "operation": "Digital Signing",
                "document_size": size_label,
                "document_size_bytes": size_bytes,
                "iteration": iteration,
                "time_ms": signing_time,
            })

            raw_results.append({
                "operation": "Signature Verification",
                "document_size": size_label,
                "document_size_bytes": size_bytes,
                "iteration": iteration,
                "time_ms": verification_time,
            })

        # Hitung statistik untuk masing-masing operasi.
        for operation, times in [
            ("Digital Signing", signing_times),
            ("Signature Verification", verification_times),
        ]:
            stats = get_statistics(times)

            summary_results.append({
                "operation": operation,
                "document_size": size_label,
                "document_size_bytes": size_bytes,
                **stats,
            })

            print(f"\n{operation}")
            print(f"Mean   : {stats['mean']:.4f} ms")
            print(f"Median : {stats['median']:.4f} ms")
            print(f"P95    : {stats['p95']:.4f} ms")
            print(f"Std Dev: {stats['std_dev']:.4f} ms")
            print(f"Min    : {stats['min']:.4f} ms")
            print(f"Max    : {stats['max']:.4f} ms")

    # Simpan seluruh pengukuran mentah ke CSV.
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=[
                "operation",
                "document_size",
                "document_size_bytes",
                "iteration",
                "time_ms",
            ],
        )
        writer.writeheader()
        writer.writerows(raw_results)

    # Simpan ringkasan statistik ke CSV terpisah.
    summary_file = "benchmark_document_sizes_summary.csv"

    with open(summary_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=[
                "operation",
                "document_size",
                "document_size_bytes",
                "mean",
                "median",
                "p95",
                "std_dev",
                "min",
                "max",
            ],
        )
        writer.writeheader()
        writer.writerows(summary_results)

    print("\n=== BENCHMARK COMPLETED ===")
    print(f"Data mentah tersimpan: {CSV_FILE}")
    print(f"Ringkasan tersimpan: {summary_file}")


if __name__ == "__main__":
    main()
