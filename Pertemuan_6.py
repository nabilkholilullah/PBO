# inheritance_lab.py

class A:
    def __init__(self):
        print("Inisialisasi A")

    def tampil(self):
        print("Metode dari A")

class B(A):
    def __init__(self):
        super().__init__()  # panggil A
        print("Inisialisasi B")

    def tampil(self):
        print("Metode dari B")
        super().tampil()  # tetap panggil A

class C(A):
    def __init__(self):
        super().__init__()  # panggil A
        print("Inisialisasi C")

    def tampil(self):
        print("Metode dari C")
        super().tampil()  # tetap panggil A

class D(B, C):  # (Diamond Problem)
    def __init__(self):
        super().__init__()  
        print("Inisialisasi D")

    def tampil(self):
        print("Metode dari D")
        super().tampil() 


# Uji coba
obj = D()
obj.tampil()

# Cek urutan 
print(D.mro())
