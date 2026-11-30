#Fetching single user

import asyncio
import httpx

async def fetch_data():
    async with httpx.AsyncClient() as client:
        response = await client.get(
            "https://jsonplaceholder.typicode.com/users/2"
        )

        response.raise_for_status()
        data = response.json()

        print(data["id"])
        print(data["username"])
        print(data["email"])



asyncio.run(fetch_data())
