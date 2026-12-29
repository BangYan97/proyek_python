from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import FloatPrompt, Prompt

console = Console()

while True:
    console.clear()
    console.print(Panel("[bold cyan]KALKULATOR HARGA JUAL & UNTUNG[/bold cyan]", border_style="green", expand=False))

    modal = FloatPrompt.ask("Masukkan harga modal (Rp)")
    jual = FloatPrompt.ask("Masukkan harga jual (Rp)")

    selisih = jual - modal
    persen = (abs(selisih) / modal * 100) if modal > 0 else 0

    table = Table(show_header=False, box=None)
    table.add_column("Label", style="bold yellow")
    table.add_column("Nilai", style="white")
    table.add_row("Harga Modal", f"Rp {modal:,.0f}")
    table.add_row("Harga Jual", f"Rp {jual:,.0f}")

    if selisih > 0:
        status = f"[bold green]UNTUNG Rp {selisih:,.0f} ({persen:.1f}%)[/bold green]"
        border = "green"
    elif selisih < 0:
        status = f"[bold red]RUGI Rp {abs(selisih):,.0f} ({persen:.1f}%)[/bold red]"
        border = "red"
    else:
        status = "[bold yellow]IMPAS (Balik Modal)[/bold yellow]"
        border = "yellow"

    table.add_row("Status", status)
    console.print(Panel(table, title="[bold cyan]Ringkasan[/bold cyan]", border_style=border, expand=False))

    if Prompt.ask("\nHitung lagi?", choices=["y", "n"], default="n") == "n":
        console.print("[bold green]Kembali ke menu utama...[/bold green]")
        break
