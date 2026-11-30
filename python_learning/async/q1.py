import asyncio

async def task(name, delay):
    print(f"{name} started")
    try:
        await asyncio.sleep(delay)
        print(f"{name} completed")
        return name
    except asyncio.CancelledError:
        print(f"{name} cancelled")
        raise

async def main():
    tasks = [
        asyncio.create_task(task("A", 1)),
        asyncio.create_task(task("B", 4)),
        asyncio.create_task(task("C", 6))
    ]

    completed, pending = await asyncio.wait(tasks, timeout= 2)

    print("Completed Tasks: ")
    for t in completed:
        print(t.result())

    for t in pending:
        t.cancel()

    await asyncio.gather(*pending, return_exceptions=True)

asyncio.run(main())
