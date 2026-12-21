import asyncio 

async def book(name):
    print("booking started")
    await asyncio.sleep(2)
    print("booking confirmed for",name)


async def main():
    asyncio.gather(book("anna"),book("jack"),book("lara"))

asyncio.run(main())