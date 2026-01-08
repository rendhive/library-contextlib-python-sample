import contextlib

@contextlib.contextmanager
def shared_resource():
    print("Resource bersama dibuka")
    yield
    print("Resource bersama ditutup")

with shared_resource() as res:
    print("Menggunakan resource bersama")
# Fungsi: Mengelola resource yang digunakan di seluruh bagian program pada saat bersamaan.
# Kondisi: Ketika Anda ingin memastikan bahwa resource dibersihkan di akhir penggunaannya.
