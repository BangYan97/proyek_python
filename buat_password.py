import secrets
import string

print("=== Generator Password Aman ===")

while True:
    try:
        panjang = int(input("\nMasukkan panjang password (minimal 6, default 12): ") or 12)
        if panjang < 6:
            print("Minimal 6 karakter biar aman. Coba lagi.")
            continue
    except ValueError:
        print("Masukkan angka yang valid.")
        continue

    pakai_angka = input("Pakai angka? (y/n): ").strip().lower() == "y"
    pakai_simbol = input("Pakai simbol? (y/n): ").strip().lower() == "y"

    karakter = string.ascii_letters
    if pakai_angka:
        karakter += string.digits
    if pakai_simbol:
        karakter += "!@#$%^&*()-_=+"

    password = "".join(secrets.choice(karakter) for _ in range(panjang))
    print("\nPassword kamu :", password)

    lagi = input("\nBuat lagi? (y/n): ").strip().lower()
    if lagi != "y":
        print("Selesai!")
        break
