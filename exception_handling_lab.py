# Program Transaksi Bank dengan Custom Exception

# 1. Membuat Custom Exception
class SaldoMinimalError(Exception):
    def __init__(self, pesan):
        super().__init__(pesan)

class RekeningBank:
    def __init__(self, pemilik, saldo):
        self.pemilik = pemilik
        self.saldo = saldo

    def tarik_tunai(self, jumlah):
        if jumlah > self.saldo:
            raise SaldoMinimalError(
                f"Saldo tidak cukup! Saldo saat ini: Rp{self.saldo}, "
                f"jumlah penarikan: Rp{jumlah}"
            )
        else:
            self.saldo -= jumlah
            return f"Penarikan Rp{jumlah} berhasil. Sisa saldo: Rp{self.saldo}"

if __name__ == "__main__":
    rekening1 = RekeningBank("Nabil", 500000)

    try:
        print(rekening1.tarik_tunai(200000))  
        print(rekening1.tarik_tunai(400000))   
    except SaldoMinimalError as e:
        print("Terjadi error:", e)
    finally:
        print("Proses pemeriksaan transaksi selesai.")
