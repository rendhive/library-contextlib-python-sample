import contextlib

with contextlib.suppress(FileNotFoundError):
    with open('non_existent_file.txt') as f:
        print(f.read())
# Fungsi: Mengabaikan kesalahan tertentu dalam konteks.
# Kondisi: Ketika Anda ingin mengabaikan pengecualian yang mungkin terjadi.
