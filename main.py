import os
import subprocess
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt

console = Console()

def clear_screen():
    os.system("clear")

def tampilkan_menu():
    clear_screen()
    console.print(
        Panel.fit(
            "[bold cyan]PROYEK PYTHON - MENU UTAMA[/bold cyan]\n[dim]BangYan97 • Termux Edition[/dim]",
            border_style="cyan",
        )
    )

    table = Table(show_header=True, header_style="bold magenta", border_style="blue")
    table.add_column("No", style="bold yellow", justify="center", width=4)
    table.add_column("Fitur / Program", style="white")
    table.add_column("File", style="dim cyan")

    daftar_menu = [
        ("1", "Kalkulator Sederhana", "kalkulator.py"),
        ("2", "Kasir Sederhana", "kasir.py"),
        ("3", "Pembuat Password", "buat_password.py"),
        ("4", "Cek Profil GitHub", "cek_github.py"),
        ("5", "Cek Cuaca", "cek_cuaca.py"),
        ("6", "Catatan Harian", "catatan.py"),
        ("7", "Cek IP & Info Koneksi", "cek_ip.py"),
        ("8", "Cek Jadwal Sholat", "jadwal_sholat.py"),
        ("0", "Keluar", "-"),
    ]

    for no, nama, file in daftar_menu:
        table.add_row(no, nama, file)

    console.print(table)

def jalankan_skrip(nama_file):
    if not os.path.exists(nama_file):
        console.print(f"[bold red]File {nama_file} tidak ditemukan![/bold red]")
    else:
        console.print()
        subprocess.run(["python", nama_file])
    console.print()
    Prompt.ask("[dim]Tekan Enter untuk kembali ke menu utama[/dim]", default="")

def main():
    peta_menu = {
        "1": "kalkulator.py",
        "2": "kasir.py",
        "3": "buat_password.py",
        "4": "cek_github.py",
        "5": "cek_cuaca.py",
        "6": "catatan.py",
        "7": "cek_ip.py",
        "8": "jadwal_sholat.py",
    }

    while True:
        tampilkan_menu()
        pilihan = Prompt.ask(
            "[bold green]Pilih menu[/bold green]",
            choices=list(peta_menu.keys()) + ["0"],
        )

        if pilihan == "0":
            console.print("[bold cyan]Terima kasih telah menggunakan program ini![/bold cyan]")
            break

        jalankan_skrip(peta_menu[pilihan])

if __name__ == "__main__":
    main()
