import contextlib

class Resource:
    def __enter__(self):
        print("Resource dibuka")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("Resource ditutup")

with Resource() as res:
    print("Menggunakan Resource dalam proyek besar")
# Fungsi: Membuat konteks untuk pengelolaan sumber daya dengan cara OOP.
# Kondisi: Ketika Anda perlu menggunakan konteks untuk pengelolaan sumber daya yang kompleks.
