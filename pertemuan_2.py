# main.py

class Laptop:
    def __init__(self, merk, ram, storage):
        self.merk = merk        # atribut merk laptop
        self.ram = ram          # atribut RAM
        self.storage = storage  # atribut kapasitas penyimpanan

    def info(self):
        return f"Laptop {self.merk} dengan RAM {self.ram}GB dan storage {self.storage}GB."


# Membuat 2 objek berbeda
laptop1 = Laptop("Lenovo", 8, 512)
laptop2 = Laptop("Asus", 16, 1024)

# Tampilkan ke console
print(laptop1.info())
print(laptop2.info())
