import asyncio

async def fetch_prices(product):
    await asyncio.sleep(2)

    prices = {
        "Laptop": 60000,
        "Mobile": 25000,
        "Tablet": 30000
    }

    return prices[product]

async def main():
    laptop, mobile, tablet = await asyncio.gather(
        fetch_prices("Laptop"),
        fetch_prices("Mobile"),
        fetch_prices("Tablet")
    )

    print("Laptop = ", laptop)
    print("Mobile = ", mobile)
    print("Tablet = ", tablet)


asyncio.run(main())
