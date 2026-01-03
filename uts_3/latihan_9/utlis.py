def input_nilai(jumlah_siswa):
    nilai = []
    for i in range(jumlah_siswa):
        n = float(input(f"Masukkan nilai siswa ke-{i+1}: "))
        nilai.append(n)
    return nilai


def hitung_rata(data_nilai):
    if len(data_nilai) == 0:
        return 0
    return sum(data_nilai) / len(data_nilai)