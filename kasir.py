while True:
    print("\n=== KALKULATOR HARGA JUAL & UNTUNG ===")
    try:
        modal = float(input("Masukkan harga modal (Rp): "))
        jual = float(input("Masukkan harga jual (Rp): "))
    except ValueError:
        print("Error: Harap masukkan angka saja, bukan huruf atau simbol!")
        continue

    selisih = jual - modal

    print("\n--- Ringkasan ---")
    print(f"Harga Modal : Rp {modal:,.0f}")
    print(f"Harga Jual  : Rp {jual:,.0f}")

    if selisih > 0:
        persen = (selisih / modal) * 100 if modal > 0 else 0
        print(f"Status      : UNTUNG Rp {selisih:,.0f} ({persen:.1f}%)")
    elif selisih < 0:
        print(f"Status      : RUGI Rp {abs(selisih):,.0f}")
    else:
        print("Status      : IMPAS (Tidak untung, tidak rugi)")

    ulang = input("\nHitung transaksi lagi? (y/n): ")
    if ulang.lower() != 'y':
        print("Selesai. Terima kasih!")
        break
