import asyncio

async def salary():
    await asyncio.sleep(2)
    print("salary generated")

async def attendence():
    await asyncio.sleep(4)
    print("attendence generated")

async def main():
    await asyncio.gather(salary(),attendence())

asyncio.run(main())