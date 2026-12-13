
import csv
import matplotlib.pyplot as plt

CSV_FILE = "benchmark_document_sizes_summary.csv"

# Urutan ukuran dokumen pada grafik
SIZE_ORDER = ["1 KB", "100 KB", "1 MB"]

# Membaca data ringkasan dari CSV
with open(CSV_FILE, "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    data = list(reader)

# Memisahkan data signing dan verification
signing = [
    row for row in data
    if row["operation"] == "Digital Signing"
]

verification = [
    row for row in data
    if row["operation"] == "Signature Verification"
]

# Mengurutkan berdasarkan ukuran dokumen
signing.sort(key=lambda x: SIZE_ORDER.index(x["document_size"]))
verification.sort(key=lambda x: SIZE_ORDER.index(x["document_size"]))


def create_chart(rows, title, filename, color=None):
    sizes = [row["document_size"] for row in rows]
    means = [float(row["mean"]) for row in rows]
    std_devs = [float(row["std_dev"]) for row in rows]

    plt.figure(figsize=(8, 5))

    plt.errorbar(
        sizes,
        means,
        yerr=std_devs,
        marker="o",
        capsize=5,
        linewidth=2,
        color=color
    )

    plt.title(title)
    plt.xlabel("Document Size")
    plt.ylabel("Execution Time (ms)")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()

    plt.savefig(filename, dpi=300)
    plt.close()

    print(f"Grafik tersimpan: {filename}")


# Grafik 1: Digital Signing
create_chart(
    signing,
    "Effect of Document Size on Digital Signing",
    "grafik_signing.png"
)

# Grafik 2: Signature Verification
create_chart(
    verification,
    "Effect of Document Size on Signature Verification",
    "grafik_verification.png"
)


# Grafik 3: Perbandingan Signing dan Verification
sizes = SIZE_ORDER
signing_means = [float(row["mean"]) for row in signing]
verification_means = [float(row["mean"]) for row in verification]

x = range(len(sizes))
width = 0.35

plt.figure(figsize=(8, 5))

bars1 = plt.bar(
    [i - width / 2 for i in x],
    signing_means,
    width,
    label="Digital Signing"
)

bars2 = plt.bar(
    [i + width / 2 for i in x],
    verification_means,
    width,
    label="Signature Verification"
)

plt.bar_label(bars1, fmt="%.2f", padding=3)
plt.bar_label(bars2, fmt="%.2f", padding=3)

plt.xticks(list(x), sizes)
plt.title("Signing and Verification Performance Comparison")
plt.xlabel("Document Size")
plt.ylabel("Execution Time (ms)")
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()

plt.savefig("grafik_perbandingan.png", dpi=300)
plt.close()

print("Comparison chart updated.")


# Skala logaritmik agar kedua operasi terlihat jelas
plt.yscale("log")

plt.xticks(list(x), sizes)
plt.title("Comparison of Signing and Verification Performance")
plt.xlabel("Ukuran Dokumen")
plt.ylabel("Waktu Eksekusi (ms, log scale)")
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()

plt.savefig("grafik_perbandingan.png", dpi=300)
plt.close()

print("Grafik perbandingan tersimpan: grafik_perbandingan.png")

print("\n=== VISUALIZATION COMPLETED ===")
