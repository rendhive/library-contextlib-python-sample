import contextlib

@contextlib.contextmanager
def simple_context():
    print("Masuk ke dalam konteks")
    yield
    print("Keluar dari konteks")

with simple_context():
    print("Menggunakan konteks")
# Fungsi: Membuat context manager sederhana dengan decorator.
# Kondisi: Ketika Anda perlu membuat pengelola konteks tanpa membuat kelas terpisah.
