import asyncio

async def task1():
    print("A")
    await asyncio.sleep(2)
    print("B")

async def task2():
    print("C")
    await asyncio.sleep(1)
    print("D")

async def main():
    await task1()
    await task2()

asyncio.run(main())

#here async keyword deos not directly help in concurrent process execution
#Important: async alone does not make tasks run concurrently. We'll learn how to run them concurrently using asyncio.gather().
