import requests
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()

def main():
    console.print(Panel.fit("[bold cyan]CEK IP & INFO KONEKSI[/bold cyan]", border_style="cyan"))
    with console.status("[bold green]Mengambil data koneksi...[/bold green]"):
        try:
            res = requests.get("http://ip-api.com/json/", timeout=10)
            data = res.json()
        except Exception as e:
            console.print(f"[bold red]Gagal terhubung ke server:[/bold red] {e}")
            return

    if data.get("status") != "success":
        console.print("[bold red]Gagal mendapatkan informasi IP.[/bold red]")
        return

    table = Table(show_header=True, header_style="bold magenta")
    table.add_column("Informasi", style="cyan")
    table.add_column("Detail", style="white")

    table.add_row("IP Publik", data.get("query", "-"))
    table.add_row("ISP / Operator", data.get("isp", "-"))
    table.add_row("Organisasi", data.get("org", "-"))
    table.add_row("Kota", data.get("city", "-"))
    table.add_row("Provinsi / Wilayah", data.get("regionName", "-"))
    table.add_row("Negara", f"{data.get('country', '-')} ({data.get('countryCode', '-')})")
    table.add_row("Zona Waktu", data.get("timezone", "-"))

    console.print(table)

if __name__ == "__main__":
    main()
