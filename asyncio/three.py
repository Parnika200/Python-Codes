import asyncio

async def fun():
    await asyncio.sleep(2)
    print("done")

async def fun2():
    await asyncio.sleep(2)
    print("done2")

async def main():
    await asyncio.gather(fun(),fun2())

asyncio.run(main())