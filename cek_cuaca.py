import subprocess

print("=== Cek Cuaca Real-Time ===")
kota = input("Masukkan nama kota (Enter untuk Bima): ").strip()
if not kota:
    kota = "Bima"

kota_url = kota.replace(" ", "+")
url = f"https://wttr.in/{kota_url}?format=j1"

jq_filter = (
    r'.current_condition[0] | '
    r'"Lokasi      : \(input_filename // "")" , '
    r'"Kondisi     : \(.weatherDesc[0].value)", '
    r'"Suhu        : \(.temp_C) °C (Terasa \(.FeelsLikeC) °C)", '
    r'"Kelembapan  : \(.humidity)%", '
    r'"Angin       : \(.windspeedKmph) km/jam"'
)

try:
    curl_proc = subprocess.run(
        ["curl", "-s", url],
        capture_output=True,
        text=True,
        check=True
    )

    if not curl_proc.stdout.strip():
        print("\nGagal mengambil data. Pastikan koneksi internet aktif.")
    else:
        jq_proc = subprocess.run(
            ["jq", "-r", jq_filter],
            input=curl_proc.stdout,
            capture_output=True,
            text=True,
            check=True
        )
        print(f"\n--- Cuaca di {kota.title()} ---")
        for baris in jq_proc.stdout.splitlines()[1:]:
            print(baris)

except subprocess.CalledProcessError:
    print("\nKota tidak ditemukan atau terjadi gangguan pada layanan cuaca.")
except Exception as e:
    print(f"\nTerjadi kesalahan: {e}")
