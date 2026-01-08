import contextlib
import urllib.request

url = 'http://example.com'

with contextlib.closing(urllib.request.urlopen(url)) as response:
    page_content = response.read()
    print("Membaca dari URL")
# Fungsi: Menjamin bahwa objek yang mendukung metode close akan ditutup.
# Kondisi: Ketika Anda bekerja dengan objek yang perlu ditutup seperti koneksi jaringan.
