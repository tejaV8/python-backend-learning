import asyncio


async def download(name, delay):
    print(f"{name} started")
    await asyncio.sleep(delay)
    print(f"{name} completed")


async def main():
    await asyncio.gather(download("A", 3), download("B", 1), download("C", 2))
    print("All downloads finished")


asyncio.run(main())
