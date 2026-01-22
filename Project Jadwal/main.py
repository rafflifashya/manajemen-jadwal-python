def tampilkan_menu():
    print("\n=== Manajemen Jadwal Kegiatan ===")
    print("1. Tambah Jadwal")
    print("2. Lihat Semua Jadwal")
    print("3. Hapus Jadwal")
    print("4. Keluar")

def main():
    # List of dictionaries untuk menyimpan data
    daftar_jadwal = []

    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (1-4): ")

        if pilihan == '1':
            nama = input("Nama Kegiatan: ")
            waktu = input("Waktu (contoh: 08:00): ")
            kegiatan = {"nama": nama, "waktu": waktu}
            daftar_jadwal.append(kegiatan)
            print("Jadwal berhasil ditambahkan!")

        elif pilihan == '2':
            print("\n--- Daftar Jadwal Saat Ini ---")
            if not daftar_jadwal:
                print("Jadwal masih kosong.")
            else:
                for i, k in enumerate(daftar_jadwal, 1):
                    print(f"{i}. {k['nama']} - Pukul {k['waktu']}")

        elif pilihan == '3':
            if not daftar_jadwal:
                print("Tidak ada jadwal yang bisa dihapus.")
                continue
            
            # Menampilkan daftar agar user tahu nomor mana yang akan dihapus
            for i, k in enumerate(daftar_jadwal, 1):
                print(f"{i}. {k['nama']}")
            
            try:
                nomor = int(input("Masukkan nomor jadwal yang ingin dihapus: "))
                if 1 <= nomor <= len(daftar_jadwal):
                    dihapus = daftar_jadwal.pop(nomor - 1)
                    print(f"Jadwal '{dihapus['nama']}' telah dihapus.")
                else:
                    print("Nomor tidak valid.")
            except ValueError:
                print("Masukkan angka yang benar.")

        elif pilihan == '4':
            print("Keluar dari program. Sampai jumpa!")
            break
        else:
            print("Pilihan tidak tersedia. Silakan coba lagi.")

if __name__ == "__main__":
    main()