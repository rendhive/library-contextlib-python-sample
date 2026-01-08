import contextlib
import asyncio

@contextlib.asynccontextmanager
async def async_resource():
    print("Async resource dibuka")
    yield
    print("Async resource ditutup")

async def main():
    async with contextlib.AsyncExitStack() as stack:
        await stack.enter_async_context(async_resource())
        print("Menggunakan async resource")

# Menjalankan event loop
asyncio.run(main())
# Fungsi: Mengelola konteks yang bersifat asinkron.
# Kondisi: Ketika Anda memerlukan pengelola konteks untuk operasi asinkron.
