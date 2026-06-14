

data_mahasiswa = [
    "Egi",77,
    "Rofik",94,
    "nang",90,
    "Dimas",81,
    "renaldi",83,
    "rudi",72,  
]

print ("\n\t\tPILIH MENU")
print("="*40)
print("1. Tampilkan Data")
print("2. Tambah Data")
print("3. Ubah Data")
print("4. Hapus Data")
print("5. Cari Data")
print("6. Urutkan Data")
print("7. Hitung Rata-rata")
print("8. Keluar")
print("="*40)

while True:
    print("\n" + "="*40)
    pilihan = input("Pilih menu: ")
    print("="*40)
    if pilihan == "1":
        print("Data Mahasiswa:")
        for i in range(0, len(data_mahasiswa), 2):
            print(f"Nama: {data_mahasiswa[i]},\t\t Nilai: {data_mahasiswa[i+1]}")
    
    elif pilihan == "2":
        nama = input("Masukkan nama mahasiswa: ")
        nilai = int(input("Masukkan nilai mahasiswa: "))
        data_mahasiswa.append(nama)
        data_mahasiswa.append(nilai)
        print("Data berhasil ditambahkan!")
    
    elif pilihan == "3":
        nama = input("Masukkan nama mahasiswa yang ingin diubah: ")
        for i in range(0, len(data_mahasiswa), 2):
            if data_mahasiswa[i] == nama:
                nama = input("Masukkan nama baru: ")
                nilai = int(input("Masukkan nilai baru: "))
                data_mahasiswa[i] = nama
                data_mahasiswa[i+1] = nilai
                print("Data berhasil diubah!")
                break
        else:
            print("Mahasiswa tidak ditemukan.")
    
    elif pilihan == "4":
        nama = input("Masukkan nama mahasiswa yang ingin dihapus: ")
        for i in range(0, len(data_mahasiswa), 2):
            if data_mahasiswa[i] == nama:
                del data_mahasiswa[i:i+2]
                print("Data berhasil dihapus!")
                break
        else:
            print("Mahasiswa tidak ditemukan.")

    elif pilihan == "5":
        nama = input("Masukkan nama mahasiswa yang ingin dicari: ")
        for i in range(0, len(data_mahasiswa), 2):
            if data_mahasiswa[i] == nama:
                print(f"Nama: {data_mahasiswa[i]}, Nilai: {data_mahasiswa[i+1]}")
                break
        else:
            print("Mahasiswa tidak ditemukan.")

    elif pilihan == "6":
        pairs = [(data_mahasiswa[i], data_mahasiswa[i+1]) for i in range(0, len(data_mahasiswa), 2)]
        pairs.sort(key=lambda x: x[1], reverse=True)
        data_mahasiswa.clear()
        for name, nilai in pairs:
            data_mahasiswa.extend([name, nilai])
        print("Data berhasil diurutkan!")

    elif pilihan == "7":
        total = sum(data_mahasiswa[i+1] for i in range(0, len(data_mahasiswa), 2))
        rata_rata = total / (len(data_mahasiswa) // 2)
        print(f"Rata-rata nilai mahasiswa: {rata_rata}")

    elif pilihan == "8":
        print("Keluar dari program.")
        break
    
    else:
        print("Pilihan tidak valid. Silakan coba lagi.")


