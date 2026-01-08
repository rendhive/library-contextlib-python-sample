import contextlib

@contextlib.contextmanager
def log_context():
    print("Log mulai")
    yield
    print("Log selesai")

with log_context():
    print("Sedang menjalankan fungsi penting")
# Fungsi: Mengelola logging dalam konteks dengan pembersihan otomatis.
# Kondisi: Ketika Anda ingin mengelola dan mencatat kegiatan dalam konteks.
