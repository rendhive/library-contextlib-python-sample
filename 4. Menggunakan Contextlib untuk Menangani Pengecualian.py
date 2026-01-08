import contextlib

@contextlib.contextmanager
def controlled_exception():
    try:
        yield
    except Exception as e:
        print(f"Terjadi kesalahan: {e}")

with controlled_exception():
    raise ValueError("Ini adalah kesalahan")
# Fungsi: Menangani pengecualian dalam pengelola konteks.
# Kondisi: Ketika Anda ingin menangani kesalahan dalam konteks tertentu tanpa menghentikan program.
