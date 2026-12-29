import random
import string
from rich.console import Console
from rich.panel import Panel
from rich.prompt import IntPrompt, Confirm

console = Console()

console.print(Panel("[bold cyan]PEMBUAT PASSWORD ACAK[/bold cyan]", border_style="green", expand=False))

panjang = IntPrompt.ask("Panjang password", default=12)
pakai_angka = Confirm.ask("Sertakan angka?", default=True)
pakai_simbol = Confirm.ask("Sertakan simbol?", default=True)

karakter = string.ascii_letters
if pakai_angka:
    karakter += string.digits
if pakai_simbol:
    karakter += string.punctuation

password = "".join(random.choice(karakter) for _ in range(panjang))

console.print(
    Panel(
        f"[bold green]{password}[/bold green]",
        title="[bold yellow]Password Baru Anda[/bold yellow]",
        border_style="cyan",
        expand=False,
    )
)






