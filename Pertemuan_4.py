# main.py

class Produk:
    def __init__(self, nama, harga, stok):
        self.nama = nama
        self.harga = harga
        self.stok = stok

    def __str__(self):
        return f"Produk: {self.nama}, Harga: Rp{self.harga}, Stok: {self.stok}"

    # Metode perbandingan
    def __eq__(self, other):
        return self.harga == other.harga

    def __lt__(self, other):
        return self.harga < other.harga

    def __gt__(self, other):
        return self.harga > other.harga


# Membuat 3 objek
produk1 = Produk("Laptop", 7000000, 10)
produk2 = Produk("Smartphone", 5000000, 20)
produk3 = Produk("Tablet", 7000000, 15)

# Print objek (uji __str__)
print(produk1)
print(produk2)
print(produk3)

# Uji perbandingan
print("Apakah Laptop lebih mahal dari Smartphone?", produk1 > produk2)
print("Apakah Smartphone lebih murah dari Tablet?", produk2 < produk3)
print("Apakah Laptop sama harganya dengan Tablet?", produk1 == produk3)
