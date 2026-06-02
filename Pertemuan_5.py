# main.py

class DompetDigital:
    def __init__(self, id_pengguna, pin, saldo):
        self.__id_pengguna = id_pengguna
        self.__pin = pin
        self.__saldo = saldo

    # Getter untuk melihat ID pengguna
    def get_id_pengguna(self):
        return self.__id_pengguna

    # cek saldo dengan PIN
    def cek_saldo(self, pin_input):
        if pin_input == self.__pin:
            return f"Saldo saat ini: Rp{self.__saldo}"
        else:
            return "PIN salah! Tidak bisa mengakses saldo."

    def tarik_tunai(self, pin_input, jumlah):
        if pin_input == self.__pin:
            if jumlah <= self.__saldo:
                self.__saldo -= jumlah
                return f"Tarik tunai Rp{jumlah} berhasil. Sisa saldo: Rp{self.__saldo}"
            else:
                return "Saldo tidak cukup!"
        else:
            return "PIN salah! Tidak bisa melakukan transaksi."


# Instansiasi objek
akun1 = DompetDigital("Nabil", "1234", 1000000)

# Uji coba metode validasi
print(akun1.get_id_pengguna())          # akses ID pengguna
print(akun1.cek_saldo("1234"))          # PIN benar
print(akun1.cek_saldo("9999"))          # PIN salah
print(akun1.tarik_tunai("1234", 200000)) # PIN benar, saldo cukup
print(akun1.tarik_tunai("1234", 900000)) # PIN benar, saldo tidak cukup
print(akun1.tarik_tunai("9999", 100000)) # PIN salah
