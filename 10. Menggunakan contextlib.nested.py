import contextlib

@contextlib.contextmanager
def context_manager_a():
    print("Konteks A dibuka")
    yield
    print("Konteks A ditutup")

@contextlib.contextmanager
def context_manager_b():
    print("Konteks B dibuka")
    yield
    print("Konteks B ditutup")

with contextlib.nested(context_manager_a(), context_manager_b()):
    print("Di dalam kedua konteks")
# Fungsi: Menggunakan context manager dalam satu blok.
# Catatan: `contextlib.nested` sudah dihapus dalam Python 3.9, gunakan dengan hati-hati.
