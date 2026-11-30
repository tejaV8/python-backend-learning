import asyncio
import httpx

async def create_student():
    async with httpx.AsyncClient() as client:
        response = await client.post(
            "https://jsonplaceholder.typicode.com/users",
            json={
                "name":"Teja",
                "email": "teja@gmail.com",
                "course": "cse"
            },
            headers={
                "Accept": "application/json",
                "Authorization": "Bearer test-token"
            }
        )

        response.raise_for_status()

        print(response.status_code)
        print(response.json())

asyncio.run(create_student())
