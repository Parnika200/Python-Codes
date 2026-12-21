import asyncio

async def fun(n):
    await asyncio.sleep(2)
    print(n*n)

async def main():
    await asyncio.gather(fun(2),fun(3),fun(4))

asyncio.run(main())
