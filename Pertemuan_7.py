# polymorphism_lab.py

# Parent Class
class AlatPembayaran:
    def proses_bayar(self, jumlah):
        print(f"Melakukan pembayaran sebesar Rp{jumlah}")

# Child Class 1: Kartu Kredit
class KartuKredit(AlatPembayaran):
    def proses_bayar(self, jumlah):
        print(f"Pembayaran Rp{jumlah} menggunakan Kartu Kredit berhasil.")

# Child Class 2: E-Wallet
class EWallet(AlatPembayaran):
    def proses_bayar(self, jumlah):
        print(f"Pembayaran Rp{jumlah} melalui E-Wallet berhasil.")

# Fungsi Duck Typing
def jalankan_transaksi(objek, jumlah):
    # Tidak peduli tipe class, yang penting punya metode proses_bayar
    objek.proses_bayar(jumlah)

# Uji coba
kartu = KartuKredit()
dompet = EWallet()

# Method Overriding
kartu.proses_bayar(100000)
dompet.proses_bayar(50000)

# Duck Typing
jalankan_transaksi(kartu, 200000)
jalankan_transaksi(dompet, 75000)
