# main.py

class Mahasiswa:
    def __init__(self, nama, daerah, nim):
        self.nama = nama
        self.daerah = daerah
        self.nim = nim


    def info(self):
        return f"Nama: {self.nama}, Daerah: {self.daerah}, NIM: {self.nim}"

  
    def asal_daerah(self):
        return f"{self.nama} berasal dari {self.daerah}"


    @staticmethod
    def universitas_info():
        return "Universitas Darussalam Gontor - Fakultas Sains dan Teknologi"


# Membuat 2 objek mahasiswa
mhs1 = Mahasiswa("Nabil", "Sulawesi", "462025611019")
mhs2 = Mahasiswa("Marcelino ", "JakartaBarat", "462025611096")


print(mhs1.info())
print(mhs1.asal_daerah())

print(mhs2.info())
print(mhs2.asal_daerah())


print(Mahasiswa.universitas_info())
print(mhs1.universitas_info())
