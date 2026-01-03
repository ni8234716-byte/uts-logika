from utils import ubah_koma_ke_float, hitung_total

print("=== KASIR SEDERHANA ===")

jumlah_orang = int(input("Masukkan jumlah orang: "))

harga1_input = input("Masukkan harga barang 1 (boleh koma): ")
harga2_input = input("Masukkan harga barang 2 (boleh koma): ")

# konversi koma ke float
harga1 = ubah_koma_ke_float(harga1_input)
harga2 = ubah_koma_ke_float(harga2_input)

# hitung total
total1 = hitung_total(jumlah_orang, harga1)
total2 = hitung_total(jumlah_orang, harga2)

print("----------------------")
print("Total 1:", total1)
print("Total 2:", total2)