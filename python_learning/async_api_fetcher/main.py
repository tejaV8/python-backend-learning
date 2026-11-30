import httpx
import asyncio


async def make_request(client: httpx.AsyncClient, url: str) -> dict | list | None:
    try:
        response = await client.get(url, timeout=5)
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


async def fetch_user(client: httpx.AsyncClient, user_id: int) -> dict | None:
    return await make_request(
        client, f"https://jsonplaceholder.typicode.com/users/{user_id}"
    )


async def fetch_posts(client: httpx.AsyncClient, user_id: int) -> list | None:
    return await make_request(
        client, f"https://jsonplaceholder.typicode.com/users/{user_id}/posts"
    )


async def main():
    async with httpx.AsyncClient() as client:
        # users = await asyncio.gather(
        #     *(fetch_user(client, user_id) for user_id in range(1, 4))
        # )

        # posts = await asyncio.gather(
        #     *(fetch_posts(client, user_id) for user_id in range(1, 4))
        # )

        results = await asyncio.gather(
            *(
                request
                for user_id in range(1, 4)
                for request in (
                    fetch_user(client, user_id),
                    fetch_posts(client, user_id),
                )
            )
        )

        users = results[0::2]
        posts = results[1::2]

        for user, post in zip(users, posts):
            if user is not None and post is not None:
                print(f"\nUser: {user['name']}")
                print(f"Email: {user['email']}")
                print(f"Total Posts: {len(post)}")
                if post:
                    print(f"First Post: {post[0]['title']}")
                else:
                    print("No posts found")


asyncio.run(main())
