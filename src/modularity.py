mahasiswa = []

class CRUD:
    def Lihat(mahasiswa):
        if len(mahasiswa) == 0:
            print("\nBelum ada data.")
        else:
            for i, mhs in enumerate(mahasiswa, start = 1):
                print(f"{i}, {mhs['nama']} | {mhs['nim']} | {mhs['ipk']}")
    
    def Tambah(mahasiswa):
        nama = input("Nama: ")
        nim = input("NIM: ")
        ipk = float(input("IPK: "))
        
        data = {
            "nama": nama,
            "nim": nim,
            "ipk": ipk
        }
        
        mahasiswa.append(data)
        print("\nData ditambahkan.")