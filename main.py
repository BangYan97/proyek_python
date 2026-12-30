import subprocess
import sys
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt

console = Console()

MENU = {
    "1": ("Kalkulator", "kalkulator.py"),
    "2": ("Kasir", "kasir.py"),
    "3": ("Buat Password", "buat_password.py"),
    "4": ("Cek Profil GitHub", "cek_github.py"),
    "5": ("Cek Cuaca", "cek_cuaca.py"),
    "6": ("Catatan", "catatan.py"),
    "7": ("Cek IP & Koneksi", "cek_ip.py"),
    "8": ("Jadwal Sholat", "jadwal_sholat.py"),
    "9": ("Timer / Pomodoro", "pomodoro.py"),
   "10": ("Build Item & Emblem MLBB", "build_ml.py"),
}

def main():
    while True:
        console.clear()
        table = Table(title="Menu Utama Proyek Python", show_header=True, header_style="bold cyan")
        table.add_column("No", style="bold yellow", justify="center", width=4)
        table.add_column("Program", style="white")
        table.add_column("File", style="dim")

        for key, (nama, file_py) in MENU.items():
            table.add_row(key, nama, file_py)
        table.add_row("0", "Keluar", "-")

        console.print(Panel(table, border_style="bright_blue", expand=False))

        try:
            pilihan = Prompt.ask("Pilih program", choices=list(MENU.keys()) + ["0"], default="0")
        except KeyboardInterrupt:
            console.print("\n[bold green]Keluar dari menu utama. Sampai jumpa![/bold green]")
            break

        if pilihan == "0":
            console.print("[bold green]Sampai jumpa![/bold green]")
            break

        nama, file_py = MENU[pilihan]
        console.print(f"\n[bold cyan]Menjalankan {nama} ({file_py})...[/bold cyan]\n")
        try:
            subprocess.run([sys.executable, file_py], check=False)
        except KeyboardInterrupt:
            console.print(f"\n[bold yellow]{nama} dihentikan. Kembali ke menu utama...[/bold yellow]")
        except Exception as e:
            console.print(f"[bold red]Gagal menjalankan {file_py}: {e}[/bold red]")

        try:
            input("\nTekan Enter untuk kembali ke menu utama...")
        except KeyboardInterrupt:
            pass

if __name__ == "__main__":
    main()
