import asyncio

STUDENT = "Yulian Mykhalchuk"

async def worker(name: str, delay: int):
    try:
        print(f"{name} стартувала")
        await asyncio.sleep(delay)
        print(f"{name} завершилась")
    except asyncio.CancelledError:
        print(f"{name} була скасована")
        raise

async def main():
    print(f"Студент: {STUDENT}")

    task1 = asyncio.create_task(worker("Task A", 5))
    task2 = asyncio.create_task(worker("Task B", 3))
    task3 = asyncio.create_task(worker("Task C", 7))

    await asyncio.sleep(2)

    print("\nСкасування Task C...\n")
    task3.cancel()

    await task1
    await task2

    try:
        await task3
    except asyncio.CancelledError:
        print("Task C успішно скасована")

asyncio.run(main())