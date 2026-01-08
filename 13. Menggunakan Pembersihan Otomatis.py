import contextlib

@contextlib.contextmanager
def temporary_file(filename):
    print("Membuka file untuk ditulis...")
    with open(filename, 'w') as f:
        yield f
    print("File ditutup.")

with temporary_file('temp.txt') as f:
    f.write('Data sementara')
# Fungsi: Menjaga file sementara dan membersihkan setelah selesai digunakan.
# Kondisi: Ketika Anda ingin menangani file sementara dengan otomatisasi pembersihan.
