import asyncio

async def get_user():
    await asyncio.sleep(2)
    return "Bhanu"

async def get_products():
    await asyncio.sleep(1)
    return ["Laptop", "Mobile", "Keyboard"]

async def main():
    user, products = await asyncio.gather(
        get_user(),
        get_products()
    )

    print(user)
    print(products)

asyncio.run(main())
