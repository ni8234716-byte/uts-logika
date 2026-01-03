def ubah_koma_ke_float(angka_koma):
    # ganti koma menjadi titik agar bisa dihitung Python
    return float(angka_koma.replace(",", "."))


def hitung_total(jumlah_orang, harga):
    return jumlah_orang * harga