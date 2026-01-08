import contextlib

@contextlib.contextmanager
def simple_context():
    print("Mulai")
    yield
    print("Selesai")

with simple_context():
    print("Di dalam konteks")
# Fungsi: Mengatur konteks sederhana dengan kemudahan penggunaan.
# Kondisi: Ketika Anda perlu mengatur dan membersihkan sumber daya dengan cara yang bersih.
