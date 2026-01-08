import contextlib

@contextlib.contextmanager
def context_one():
    print("Konteks 1 dimulai")
    yield
    print("Konteks 1 berakhir")

@contextlib.contextmanager
def context_two():
    print("Konteks 2 dimulai")
    yield
    print("Konteks 2 berakhir")

with context_one(), context_two():
    print("Dalam kedua konteks")
# Fungsi: Menggabungkan beberapa pengelola konteks dalam satu blok.
# Kondisi: Ketika Anda ingin menggunakan lebih dari satu konteks secara bersamaan.
