import contextlib
import io

f = io.StringIO()

with contextlib.redirect_stdout(f):
    print("Ini akan dialihkan ke string IO")

output = f.getvalue()
print("Output yang dialihkan:", output)
# Fungsi: Mengalihkan output standar ke objek lain.
# Kondisi: Ketika Anda ingin menangkap output dari fungsi yang mencetak ke standar.
