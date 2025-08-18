import time
import asyncio

async def test1(name:str):
    print(f"start {name}:")
    await asyncio.sleep(1)
    print(f"end {name}:")


async def main():
    tasks = [test1(i) for i in range(3)]
    await asyncio.gather(*tasks)

if __name__ == '__main__':
    start_time = time.time()
    asyncio.run(main())
    end_time = time.time()
    print(f"cost time:{end_time-start_time}s")