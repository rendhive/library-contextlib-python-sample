import contextlib

@contextlib.contextmanager
def open_file(filename):
    f = open(filename)
    try:
        yield f
    finally:
        f.close()

with open_file('test.txt') as f:
    f.write('Hello, World!')
# Fungsi: Mengelola membuka dan menutup file menggunakan context manager.
# Kondisi: Ketika Anda ingin memastikan file selalu ditutup setelah digunakan.
