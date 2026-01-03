import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from utils import

print("=== HITUNG LUAS BANGUN ===")
print("1. Setengah Lingkaran")
print("2. Seperempat Lingkaran")
print("3. Elips")
print("4. Cincin (Annulus)")
print("5. Segitiga Sama Sisi")
print("6. Segitiga Siku-siku")
print("7. Oktagon")
print("8. Dekagon")
print("9. Jajar Genjang (dengan sudut)")
print("10. Trapesium Sama Kaki")

pilih = int(input("Pilih bangun datar (1-10): "))

if pilih == 1:
    r = float(input("Masukkan jari-jari: "))
    print("Luas =", setengah_lingkaran(r))

elif pilih == 2:
    r = float(input("Masukkan jari-jari: "))
    print("Luas =", seperempat_lingkaran(r))

elif pilih == 3:
    a = float(input("Masukkan sumbu panjang: "))
    b = float(input("Masukkan sumbu pendek: "))
    print("Luas =", elips(a, b))

elif pilih == 4:
    R = float(input("Masukkan jari-jari luar: "))
    r = float(input("Masukkan jari-jari dalam: "))
    print("Luas =", cincin(R, r))

elif pilih == 5:
    s = float(input("Masukkan sisi: "))
    print("Luas =", segitiga_sama_sisi(s))

elif pilih == 6:
    a = float(input("Masukkan sisi alas: "))
    b = float(input("Masukkan sisi tinggi: "))
    print("Luas =", segitiga_siku(a, b))

elif pilih == 7:
    s = float(input("Masukkan sisi: "))
    print("Luas =", oktagon(s))

elif pilih == 8:
    s = float(input("Masukkan sisi: "))
    print("Luas =", dekagon(s))

elif pilih == 9:
    a = float(input("Masukkan sisi pertama: "))
    b = float(input("Masukkan sisi kedua: "))
    sudut = float(input("Masukkan sudut (derajat): "))
    print("Luas =", jajar_genjang_sudut(a, b, sudut))

elif pilih == 10:
    a = float(input("Masukkan sisi atas: "))
    b = float(input("Masukkan sisi bawah: "))
    t = float(input("Masukkan tinggi: "))
    print("Luas =", trapesium_sama_kaki(a, b, t))

else:
    print("Pilihan tidak valid!")

print("\n=== PROGRAM SELESAI ===")