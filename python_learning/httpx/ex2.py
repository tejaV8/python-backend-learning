import asyncio
import httpx

async def fetch_data(client, user_id):
    response = await client.get(f"https://jsonplaceholder.typicode.com/users/{user_id}")

    response.raise_for_status()

    return response.json()

async def main():
    async with httpx.AsyncClient() as client:
        users = await asyncio.gather(*(fetch_data(client, user_id) for user_id in range(1,6)))

        for user in users:
            print(user["id"])
            print(user["username"])
            print(user["email"])

asyncio.run(main())
