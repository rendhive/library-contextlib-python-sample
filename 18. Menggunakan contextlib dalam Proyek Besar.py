import contextlib

@contextlib.contextmanager
def project_context():
    print("Memulai proyek...")
    yield
    print("Proyek selesai!")

with project_context():
    print("Bekerja dalam proyek besar")
# Fungsi: Membuat konteks untuk proyek besar dengan pembersihan akhir.
# Kondisi: Ketika Anda menangani tugas-tugas besar yang memerlukan pengelolaan pembersihan di awal dan akhir.
