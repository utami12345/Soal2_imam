def input_data():
    nama = input("Masukkan nama barang: ")
    jumlah = int(input("Masukkan jumlah barang: "))
    harga = float(input("Masukkan harga per barang: "))
    return nama, jumlah, harga


def hitung_subtotal(jumlah, harga):
    return jumlah * harga


def hitung_diskon(subtotal):
    if subtotal >= 500000:
        return 0.25
    elif subtotal >= 250000:
        return 0.15
    elif subtotal >= 100000:
        return 0.10
    else:
        return 0.0


def hitung_pajak(total_setelah_diskon):
    return total_setelah_diskon * 0.11


def hitung_total(subtotal, diskon):
    potongan = subtotal * diskon
    setelah_diskon = subtotal - potongan
    pajak = hitung_pajak(setelah_diskon)
    total_akhir = setelah_diskon + pajak
    return potongan, pajak, total_akhir


def tampilkan_hasil(nama, subtotal, diskon, potongan, pajak, total):
    print("\n===== STRUK PEMBELIAN =====")
    print(f"Nama Barang     : {nama}")
    print(f"Subtotal        : Rp{subtotal:,.0f}")
    print(f"Diskon          : {diskon * 100:.0f}%")
    print(f"Potongan        : Rp{potongan:,.0f}")
    print(f"Pajak (11%)     : Rp{pajak:,.0f}")
    print(f"Total Bayar     : Rp{total:,.0f}")


def main():
    nama, jumlah, harga = input_data()
    subtotal = hitung_subtotal(jumlah, harga)
    diskon = hitung_diskon(subtotal)
    potongan, pajak, total = hitung_total(subtotal, diskon)
    tampilkan_hasil(nama, subtotal, diskon, potongan, pajak, total)


if __name__ == "__main__":
    main()