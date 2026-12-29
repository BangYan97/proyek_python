import requests
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt

console = Console()
kota = Prompt.ask("Masukkan nama kota/kecamatan", default="Soromandi")

with console.status(f"[bold cyan]Mengecek cuaca di {kota}...[/bold cyan]"):
    res = requests.get(f"https://wttr.in/{kota}?format=j1")

if res.status_code == 200:
    data = res.json()["current_condition"][0]
    suhu = data["temp_C"]
    terasa = data["FeelsLikeC"]
    kelembapan = data["humidity"]
    kondisi = data["weatherDesc"][0]["value"]

    info = (
        f"[bold yellow]Kondisi    :[/bold yellow] {kondisi}\n"
        f"[bold yellow]Suhu       :[/bold yellow] {suhu}°C (Terasa seperti {terasa}°C)\n"
        f"[bold yellow]Kelembapan :[/bold yellow] {kelembapan}%"
    )
    console.print(Panel(info, title=f"[bold green]Cuaca Saat Ini: {kota.title()}[/bold green]", border_style="blue", expand=False))
else:
    console.print("[bold red]Gagal mengambil data cuaca.[/bold red]")
