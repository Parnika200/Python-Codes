import asyncio
async def fun():
    for i in range(6):
        await asyncio.sleep(2)
        print(i)

asyncio.run(fun())