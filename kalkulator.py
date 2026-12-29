from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt, FloatPrompt

console = Console()

while True:
    console.clear()
    console.print(Panel("[bold cyan]KALKULATOR SEDERHANA[/bold cyan]", border_style="green", expand=False))

    try:
        angka1 = FloatPrompt.ask("Masukkan angka pertama")
        operasi = Prompt.ask("Pilih operasi", choices=["+", "-", "*", "/"])
        angka2 = FloatPrompt.ask("Masukkan angka kedua")

        if operasi == "+":
            hasil = angka1 + angka2
        elif operasi == "-":
            hasil = angka1 - angka2
        elif operasi == "*":
            hasil = angka1 * angka2
        elif operasi == "/":
            if angka2 == 0:
                console.print("[bold red]Error: Tidak bisa membagi dengan nol![/bold red]")
                if Prompt.ask("\nHitung lagi?", choices=["y", "n"], default="y") == "n":
                    break
                continue
            hasil = angka1 / angka2

        info = f"[bold yellow]{angka1} {operasi} {angka2} =[/bold yellow] [bold green]{hasil}[/bold green]"
        console.print(Panel(info, title="[bold green]Hasil[/bold green]", border_style="cyan", expand=False))

    except Exception as e:
        console.print(f"[bold red]Terjadi kesalahan:[/bold red] {e}")

    if Prompt.ask("\nHitung lagi?", choices=["y", "n"], default="n") == "n":
        console.print("[bold green]Kembali ke menu utama...[/bold green]")
        break
