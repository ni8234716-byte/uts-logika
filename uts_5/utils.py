import math

def input_angka(teks):
    while True:
        try:
            return float(input(teks))
        except ValueError:
            print("Masukkan angka yang benar!")

def setengah_lingkaran():
    r = input_angka("Masukkan jari-jari: ")
    luas = 0.5 * math.pi * r * r
    print("Luas Setengah Lingkaran =", round(luas, 2))

def elips():
    a = input_angka("Masukkan sumbu panjang: ")
    b = input_angka("Masukkan sumbu pendek: ")
    luas = math.pi * a * b
    print("Luas Elips =", round(luas, 2))

def oktagon():
    s = input_angka("Masukkan panjang sisi: ")
    luas = 2 * (1 + math.sqrt(2)) * s * s
    print("Luas Segi Delapan =", round(luas, 2))

def segitiga_sama_sisi():
    s = input_angka("Masukkan panjang sisi: ")
    luas = (math.sqrt(3) / 4) * s * s
    print("Luas Segitiga Sama Sisi =", round(luas, 2))

def segitiga_sama_kaki():
    alas = input_angka("Masukkan alas: ")
    tinggi = input_angka("Masukkan tinggi: ")
    luas = 0.5 * alas * tinggi
    print("Luas Segitiga Sama Kaki =", round(luas, 2))