import asyncio
async def fun():
    await asyncio.sleep(2)
    print("heelo")

async def fun2():
    await asyncio.sleep(2)
    print("bye")

async def main():
    t=asyncio.create_task(fun())
    t2=asyncio.create_task(fun2())
    await asyncio.gather(t,t2)

asyncio.run(main())