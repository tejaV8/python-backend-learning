import asyncio
import httpx

async def fetch_data(client, user_id):
    try:
        response = await client.get(f"https://jsonplaceholder.typicode.com/users/{user_id}", timeout=5)

        response.raise_for_status()

        return response.json()

    except httpx.TimeoutException:
        print("Request Timed out!")
        return None

    except httpx.HTTPStatusError as e:
        print(f"HTTP Error: {e.response.status_code}")
        return None

    except httpx.RequestError as e:
        print(f"Network error: {e}")
        return None


async def main():

    limits = httpx.Limits(
        max_connections=3,
        max_keepalive_connections=2
    )

    async with httpx.AsyncClient(limits=limits) as client:
        users = await asyncio.gather(*(fetch_data(client, user_id) for user_id in range(1,11)))

        for user in users:
            if user is not None:
                # print(user["id"])
                print(user["username"])
                # print(user["email"])

asyncio.run(main())
