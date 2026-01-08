import contextlib

@contextlib.contextmanager
def resource1():
    print("Resource 1 dibuka")
    yield
    print("Resource 1 ditutup")

@contextlib.contextmanager
def resource2():
    print("Resource 2 dibuka")
    yield
    print("Resource 2 ditutup")

with contextlib.ExitStack() as stack:
    stack.enter_context(resource1())
    stack.enter_context(resource2())
    
    print("Menggunakan kedua resource")
# Fungsi: Mengelola banyak konteks dengan lebih fleksibel.
# Kondisi: Ketika Anda ingin mengelola beberapa sumber daya secara bersamaan.
