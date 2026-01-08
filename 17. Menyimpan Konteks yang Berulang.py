import contextlib

@contextlib.contextmanager
def repeat_context(n):
    for _ in range(n):
        yield

with repeat_context(3):
    print("Ini akan dicetak 3 kali")
# Fungsi: Membuat konteks yang dapat diulang.
# Kondisi: Ketika Anda ingin mengulangi tindakan dalam konteks tertentu.
