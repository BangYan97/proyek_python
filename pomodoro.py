import time
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt, IntPrompt

console = Console()

def hitung_mundur(menit, label):
    detik_total = int(menit * 60)
    try:
        while detik_total > 0:
            menit_sisa, detik_sisa = divmod(detik_total, 60)
            tampilan = f"{menit_sisa:02d}:{detik_sisa:02d}"
            console.clear()
            console.print(Panel(
                f"[bold cyan]{label}[/bold cyan]\n\n[bold green]{tampilan}[/bold green]",
                title="Timer Pomodoro",
                border_style="bright_blue",
                expand=False
            ))
            console.print("[dim]Tekan Ctrl+C untuk berhenti lebih awal.[/dim]")
            time.sleep(1)
            detik_total -= 1

        console.clear()
        console.print(Panel(
            f"[bold yellow]Waktu {label} Selesai![/bold yellow]\a",
            title="Selesai",
            border_style="green",
            expand=False
        ))
    except KeyboardInterrupt:
        console.print("\n[bold red]Timer dihentikan.[/bold red]")

def main():
    while True:
        console.print("\n[bold magenta]=== TIMER / POMODORO ===[/bold magenta]")
        console.print("1. Fokus Kerja (25 menit)")
        console.print("2. Istirahat Pendek (5 menit)")
        console.print("3. Istirahat Panjang (15 menit)")
        console.print("4. Atur Waktu Sendiri")
        console.print("0. Kembali ke Menu Utama")

        pilihan = Prompt.ask("Pilih mode", choices=["1", "2", "3", "4", "0"], default="1")

        if pilihan == "1":
            hitung_mundur(25, "Fokus Kerja")
        elif pilihan == "2":
            hitung_mundur(5, "Istirahat Pendek")
        elif pilihan == "3":
            hitung_mundur(15, "Istirahat Panjang")
        elif pilihan == "4":
            menit = IntPrompt.ask("Masukkan durasi (menit)", default=10)
            if menit > 0:
                hitung_mundur(menit, f"Timer {menit} Menit")
            else:
                console.print("[red]Durasi harus lebih dari 0.[/red]")
        elif pilihan == "0":
            break

if __name__ == "__main__":
    main()
