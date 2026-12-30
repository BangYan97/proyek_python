import json
import os
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.prompt import Prompt

console = Console()
FILE_DATA = "data_ml.json"

DATA_AWAL = {
    "chou": {
        "role": "Fighter / Roam",
        "spell": "Flicker",
        "emblem": "Assassin (Rupture, Master Assassin, Lethal Ignition)",
        "items": ["Tough Boots", "Blade of the Heptaseas", "Hunter Strike", "Blade of Despair", "Malefic Roar", "Immortality"]
    },
    "gusion": {
        "role": "Assassin / Mid",
        "spell": "Execute / Retribution",
        "emblem": "Assassin (Rupture, Weapons Master, Lethal Ignition)",
        "items": ["Arcane Boots", "Genius Wand", "Holy Crystal", "Glowing Wand", "Divine Glaive", "Winter Crown"]
    },
    "layla": {
        "role": "Marksman",
        "spell": "Flicker / Sprint",
        "emblem": "Marksman (Swift, Weapons Master, Quantum Charge)",
        "items": ["Swift Boots", "Windtalker", "Berserker's Fury", "Malefic Roar", "Haas's Claws", "Blade of Despair"]
    }
}

def muat_data():
    if os.path.exists(FILE_DATA):
        with open(FILE_DATA, "r") as f:
            return json.load(f)
    with open(FILE_DATA, "w") as f:
        json.dump(DATA_AWAL, f, indent=2)
    return DATA_AWAL

def simpan_data(data):
    with open(FILE_DATA, "w") as f:
        json.dump(data, f, indent=2)

def tampilkan_build(nama, info):
    table = Table(title=f"Build Hero: {nama.upper()}", border_style="cyan")
    table.add_column("Kategori", style="bold yellow")
    table.add_column("Detail", style="white")
    table.add_row("Role", info["role"])
    table.add_row("Battle Spell", info["spell"])
    table.add_row("Emblem", info["emblem"])
    table.add_row("6 Item", "\n".join([f"{i+1}. {item}" for i, item in enumerate(info["items"])]))
    console.print(table)

def main():
    data = muat_data()
    while True:
        console.print(Panel("[bold magenta]BUILD ITEM & EMBLEM MLBB[/bold magenta]\n[dim]1. Cari Build Hero\n2. Tambah/Ubah Racikan Hero\n3. Lihat Daftar Hero\n0. Keluar[/dim]", expand=False, border_style="blue"))
        pilih = Prompt.ask("Pilih menu", choices=["1", "2", "3", "0"])

        if pilih == "1":
            nama = Prompt.ask("Masukkan nama hero").strip().lower()
            if nama in data:
                tampilkan_build(nama, data[nama])
            else:
                console.print(f"[red]Hero '{nama}' belum ada di database.[/red]")
        elif pilih == "2":
            nama = Prompt.ask("Nama hero").strip().lower()
            role = Prompt.ask("Role")
            spell = Prompt.ask("Battle Spell")
            emblem = Prompt.ask("Emblem & Talent")
            items = [Prompt.ask(f"Item {i+1}") for i in range(6)]
            data[nama] = {"role": role, "spell": spell, "emblem": emblem, "items": items}
            simpan_data(data)
            console.print(f"[green]Build untuk '{nama.upper()}' berhasil disimpan![/green]")
        elif pilih == "3":
            daftar = ", ".join([h.title() for h in sorted(data.keys())])
            console.print(Panel(daftar, title="Hero Tersimpan", border_style="green"))
        else:
            break

if __name__ == "__main__":
    main()
