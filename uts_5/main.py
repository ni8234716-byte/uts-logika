import utils

while True:
    print("\n===== MENU BANGUN DATAR =====")
    print("1. Setengah Lingkaran")
    print("2. Elips")
    print("3. Segi Delapan (Oktagon)")
    print("4. Segitiga Sama Sisi")
    print("5. Segitiga Sama Kaki")
    print("6. Keluar")

    pilihan = input("Pilih menu (1-6): ")

    if pilihan == "1":
        utils.setengah_lingkaran()
    elif pilihan == "2":
        utils.elips()
    elif pilihan == "3":
        utils.oktagon()
    elif pilihan == "4":
        utils.segitiga_sama_sisi()
    elif pilihan == "5":
        utils.segitiga_sama_kaki()
    elif pilihan == "6":
        print("Program selesai. Terima kasih")
        break
    else:
        print("Pilihan tidak valid!")

    input("\nTekan ENTER untuk kembali ke menu...")