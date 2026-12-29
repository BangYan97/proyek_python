import requests
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.table import Table

console = Console()
username = Prompt.ask("Masukkan username GitHub", default="BangYan97")

with console.status(f"[bold cyan]Mengambil data {username}...[/bold cyan]"):
    res = requests.get(f"https://api.github.com/users/{username}")

if res.status_code == 200:
    data = res.json()
    table = Table(show_header=False, box=None)
    table.add_column("Field", style="bold yellow")
    table.add_column("Value", style="white")

    table.add_row("Nama", str(data.get("name") or "-"))
    table.add_row("Username", data.get("login", "-"))
    table.add_row("Repo Publik", str(data.get("public_repos", 0)))
    table.add_row("Followers", str(data.get("followers", 0)))
    table.add_row("Bio", str(data.get("bio") or "-"))

    console.print(Panel(table, title=f"[bold green]Profil GitHub: {username}[/bold green]", border_style="cyan", expand=False))
else:
    console.print(f"[bold red]Gagal! User '{username}' tidak ditemukan.[/bold red]")
