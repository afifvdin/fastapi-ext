import asyncio
import time


async def make_coffee():
    await asyncio.sleep(5)
    print("Coffee ready")


async def make_toast():
    await asyncio.sleep(2)
    print("Toast ready")


async def main():
    start_time = time.time()
    await asyncio.gather(
        asyncio.create_task(make_coffee()), asyncio.create_task(make_toast())
    )
    end_time = time.time()
    print(f"Total time taken: {end_time - start_time:.2f} seconds")


if __name__ == "__main__":
    asyncio.run(main())
