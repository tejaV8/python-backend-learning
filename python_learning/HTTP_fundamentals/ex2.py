import asyncio
import httpx

async def fetch_user():
    async with httpx.AsyncClient() as client:
        response = await client.get(
            "https://jsonplaceholder.typicode.com/posts",
            params={
                "userId":2,
                "_limit": 5
            }
        )

        response.raise_for_status()

        for post in response.json():
            print(f"ID: {post['id']} | Title: {post['title']}")


asyncio.run(fetch_user())
