import asyncio

async def get_user():
    await asyncio.sleep(2)
    return "Bhanu"

async def main():
    user = await get_user()
    print(user)

asyncio.run(main())
