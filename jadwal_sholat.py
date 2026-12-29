import requests
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.prompt import Prompt

console = Console()

def main():
    console.print(Panel.fit("[bold green]JADWAL SHOLAT HARIAN[/bold green]", border_style="green"))
    kota = Prompt.ask("Masukkan nama kota", default="Bima")
    negara = Prompt.ask("Masukkan negara", default="Indonesia")

    url = f"https://api.aladhan.com/v1/timingsByCity?city={kota}&country={negara}&method=20"

    with console.status(f"[bold green]Mengambil jadwal sholat untuk {kota}...[/bold green]"):
        try:
            res = requests.get(url, timeout=10)
            data = res.json()
        except Exception as e:
            console.print(f"[bold red]Gagal terhubung ke API Aladhan:[/bold red] {e}")
            return

    if data.get("code") != 200:
        console.print("[bold red]Kota tidak ditemukan atau terjadi kesalahan pada API.[/bold red]")
        return

    timings = data["data"]["timings"]
    tanggal_masehi = data["data"]["date"]["readable"]
    hijri = data["data"]["date"]["hijri"]
    tanggal_hijriah = f"{hijri['day']} {hijri['month']['en']} {hijri['year']} H"

    console.print(f"\n[bold yellow]Lokasi:[/bold yellow] {kota}, {negara}")
    console.print(f"[bold yellow]Tanggal:[/bold yellow] {tanggal_masehi} ({tanggal_hijriah})\n")

    table = Table(show_header=True, header_style="bold green")
    table.add_column("Waktu Sholat", style="cyan", justify="left")
    table.add_column("Jam (Waktu Lokal)", style="white", justify="center")

    daftar_waktu = [
        ("Imsak", "Imsak"),
        ("Subuh", "Fajr"),
        ("Terbit", "Sunrise"),
        ("Dzuhur", "Dhuhr"),
        ("Ashar", "Asr"),
        ("Maghrib", "Maghrib"),
        ("Isya", "Isha"),
    ]

    for nama, kunci in daftar_waktu:
        jam = timings.get(kunci, "-").split(" ")[0]
        table.add_row(nama, jam)

    console.print(table)

if __name__ == "__main__":
    main()
