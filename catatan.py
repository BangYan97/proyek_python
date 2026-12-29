import json
import os
from datetime import datetime
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt, IntPrompt
from rich.table import Table

console = Console()
FILE_DATA = "data_catatan.json"


def muat_data():
  if os.path.exists(FILE_DATA):
    with open(FILE_DATA, "r", encoding="utf-8") as f:
      return json.load(f)
  return []


def simpan_data(data):
  with open(FILE_DATA, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)


def tampilkan_catatan(data):
  if not data:
    console.print("[dim italic]Belum ada catatan tersimpan.[/dim italic]\n")
    return

  table = Table(
      title="Daftar Catatan / Tugas",
      show_header=True,
      header_style="bold cyan",
  )
  table.add_column("No", style="bold yellow", width=4, justify="center")
  table.add_column("Status", width=8, justify="center")
  table.add_column("Catatan", style="white")
  table.add_column("Tanggal", style="dim")

  for i, item in enumerate(data, start=1):
    status = "[bold green]Selesai[/bold green]" if item["selesai"] else "[bold red]Belum[/bold red]"
    table.add_row(str(i), status, item["teks"], item["tanggal"])

  console.print(table)
  console.print()


def main():
  data = muat_data()
  while True:
    console.clear()
    console.print(
        Panel(
            "[bold cyan]CATATAN HARIAN & TO-DO LIST[/bold cyan]",
            border_style="green",
            expand=False,
        )
    )
    tampilkan_catatan(data)

    console.print(
        "[bold yellow]1.[/bold yellow] Tambah Catatan  "
        "[bold yellow]2.[/bold yellow] Tandai Selesai  "
        "[bold yellow]3.[/bold yellow] Hapus Catatan  "
        "[bold yellow]0.[/bold yellow] Kembali"
    )
    pilihan = Prompt.ask(
        "\nPilih aksi", choices=["0", "1", "2", "3"], default="0"
    )

    if pilihan == "1":
      teks = Prompt.ask("Tulis catatan baru").strip()
      if teks:
        data.append({
            "teks": teks,
            "selesai": False,
            "tanggal": datetime.now().strftime("%d/%m/%Y %H:%M"),
        })
        simpan_data(data)
    elif pilihan == "2" and data:
      nomor = IntPrompt.ask("Nomor catatan yang sudah selesai")
      if 1 <= nomor <= len(data):
        data[nomor - 1]["selesai"] = not data[nomor - 1]["selesai"]
        simpan_data(data)
    elif pilihan == "3" and data:
      nomor = IntPrompt.ask("Nomor catatan yang akan dihapus")
      if 1 <= nomor <= len(data):
        data.pop(nomor - 1)
        simpan_data(data)
    elif pilihan == "0":
      break


if __name__ == "__main__":
  main()
