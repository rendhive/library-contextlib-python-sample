import contextlib

class Resource:
    def __enter__(self):
        print("Resource dibuka")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("Resource ditutup")

with Resource() as res:
    print("Menggunakan Resource")
# Fungsi: Membuat pengelola konteks menggunakan metode __enter__ dan __exit__.
# Kondisi: Ketika Anda membutuhkan logika pembersihan khusus saat menggunakan objek.
