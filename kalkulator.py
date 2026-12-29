while True:
    angka1 = float(input("Masukkan angka pertama: "))
    operasi = input("Pilih operasi (+, -, *, /): ")
    angka2 = float(input("Masukkan angka kedua: "))

    if operasi == "+":
        print("Hasil:", angka1 + angka2)
    elif operasi == "-":
        print("Hasil:", angka1 - angka2)
    elif operasi == "*":
        print("Hasil:", angka1 * angka2)
    elif operasi == "/":
        print("Hasil:", angka1 / angka2)

    ulang = input("Hitung lagi? (y/n): ")
    if ulang.lower() != "y":
        break
