import os
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.table import Table

console = Console()


def jalankan_script(nama_file):
  console.clear()
  if os.path.exists(nama_file):
    os.system(f"python {nama_file}")
  else:
    console.print(
        f"[bold red]Error:[/bold red] File {nama_file} tidak ditemukan."
    )
  input("\nTekan Enter untuk kembali ke menu...")


def tampilkan_menu():
  while True:
    console.clear()
    table = Table(
        title="Menu Utama Proyek Python - Bang Yan",
        show_header=True,
        header_style="bold cyan",
    )
    table.add_column("No", style="bold yellow", width=4, justify="center")
    table.add_column("Nama Program", style="white")
    table.add_column("File", style="dim")

    table.add_row("1", "Kalkulator", "kalkulator.py")
    table.add_row("2", "Aplikasi Kasir", "kasir.py")
    table.add_row("3", "Buat Password", "buat_password.py")
    table.add_row("4", "Cek Profil GitHub", "cek_github.py")
    table.add_row("5", "Cek Cuaca", "cek_cuaca.py")
    table.add_row("6", "Catatan / To-Do List", "catatan.py")
    table.add_row("0", "Keluar", "-")

    console.print(Panel(table, border_style="green", expand=False))

    pilihan = Prompt.ask(
    "\nPilih menu", choices=["0", "1", "2", "3", "4", "5", "6"], default="0")

    if pilihan == "1":
      jalankan_script("kalkulator.py")
    elif pilihan == "2":
      jalankan_script("kasir.py")
    elif pilihan == "3":
      jalankan_script("buat_password.py")
    elif pilihan == "4":
      jalankan_script("cek_github.py")
    elif pilihan == "5":
      jalankan_script("cek_cuaca.py")
    elif pilihan == "6":
        jalankan_script("catatan.py")
    elif pilihan == "0":
      console.print("[bold green]Terima kasih! Sampai jumpa.[/bold green]")
      break


if __name__ == "__main__":
  tampilkan_menu()
