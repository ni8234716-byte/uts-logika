from utils import parse_nilai, tentukan_kelulusan

# Input nilai dari pengguna
data = input("Masukkan nilai (pisahkan dengan koma): ")

# Mengubah input menjadi list nilai
nilai = parse_nilai(data)

# Menentukan kelulusan
rata_rata, status = tentukan_kelulusan(nilai)

# Menampilkan hasil
print("Daftar nilai:", nilai)
print("Rata-rata nilai:", rata_rata)
print("Status kelulusan:", status)