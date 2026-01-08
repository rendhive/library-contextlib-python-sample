import contextlib

with contextlib.suppress(KeyError):
    my_dict = {'a': 1, 'b': 2}
    print(my_dict['c'])  # Tidak ada KeyError yang diekspor
# Fungsi: Mengabaikan pengecualian tertentu tanpa menghentikan program.
# Kondisi: Ketika Anda ingin mengabaikan kesalahan tertentu tanpa melakukan penanganan eksepsi secara manual.
