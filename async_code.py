# import asyncio

# # A coroutine task which consumes time for execution
# async def fetch_data(delay):
#     print("Fetching data...")
#     await asyncio.sleep(delay)
#     print("Data Fetched!")
#     return {"data": "Some Data"}

# async def sayHello():
#     print("Saying Hello between task execution")
#     return 42

# async def main():
#     print("Start of main coroutine\n------------------")
#     task = asyncio.create_task(fetch_data(2))
#     task2 = asyncio.create_task(sayHello())

#     # Await the fetch_data coroutine, pausing execution of the main until the fetch_data completes
#     result = await task
#     await task2
    
#     print(f"Received results: {result}")
#     print("------------------\nEnd of main coroutine")


# asyncio.run(main())

import asyncio
import time

# # Exercise 1
# def syncfoo():
#     print("Sync Task started")
#     time.sleep(2)
#     print("Sync Task ended")

# async def asyncfoo():
#     print("async task started")
#     await asyncio.sleep(2)
#     print("async task finished")

# async def main():
#     syncfoo()
#     await asyncfoo()

# asyncio.run(main())


# # Exercise-2
# async def foo():
#     print("Task Started")
#     await asyncio.sleep(1)
#     print("Task finished")

# async def main():
#     print("Coroutines created")
#     task1 = foo()
#     task2 = foo()

#     await task1
#     await task2

# asyncio.run(main())


# #Exercise-3
# async def A():
#     print("Task A started")
#     await asyncio.sleep(2)
#     print("Task A finished")

# async def B():
#     print("Task B started")
#     await asyncio.sleep(1)
#     print("Task B finished")

# async def C():
#     print("Task C started")
#     await asyncio.sleep(3)
#     print("Task C finished")

# async def main():
#     await A()
#     await B()
#     await C()

# asyncio.run(main())


# # Exercise-4
# async def A():
#     print("Task A started")
#     await asyncio.sleep(2)
#     print("Task A finished")

# async def B():
#     print("Task B started")
#     await asyncio.sleep(1)
#     print("Task B finished")

# async def C():
#     print("Task C started")
#     await asyncio.sleep(3)
#     print("Task C finished")

# async def main():
#     results = await asyncio.gather(
#         A(),
#         B(),
#         C()
#     )
#     print(results)

# asyncio.run(main())


# # Exercise-5
# async def foo1():
#     print("Task-1 started")
#     await asyncio.sleep(2)
#     print("Task-1 finished")

# async def foo2():
#     print("Task-2 started")
#     await asyncio.sleep(1)
#     print("Task-2 finished")

# async def main():
#     task1 = asyncio.create_task(foo1())
#     task2 = asyncio.create_task(foo2())

#     await task1
#     await task2

# asyncio.run(main())


#Tasks

# 1. Using asyncio.create_task()
# import asyncio

# async def foo(id: int, username: str, delay: int):
#     print("Starting task 1")
#     await asyncio.sleep(delay=delay)
#     print("Task 1 execution finished!")
#     return f"{id} with name as {username} fetched"

# async def foo2(id: int, username: str, delay: int):
#     print("Starting task 2")
#     await asyncio.sleep(delay=delay)
#     print("Task 2 execution finished!")
#     return f"{id} with name as {username} fetched"


# async def main():
#     print("Starting sequence concurrently using tasks")

#     task1 = asyncio.create_task(foo(1, "Kanaad", 5))
#     task2 = asyncio.create_task(foo2(2, "Max", 1))

#     r1 = await task1
#     r2 = await task2

#     print(r1, r2)

# asyncio.run(main())


# 2. Using .gather() function
# import asyncio

# async def foo(id: int, username: str, delay: int):
#     print("Starting task 1")
#     await asyncio.sleep(delay=delay)
#     print("Task 1 execution finished!")
#     return f"{id} with name as {username} fetched"

# async def foo2(id: int, username: str, delay: int):
#     print("Starting task 2")
#     await asyncio.sleep(delay=delay)
#     print("Task 2 execution finished!")
#     return f"{id} with name as {username} fetched"


# async def main():
#     print("Starting sequence concurrently using tasks")

#     tasks = await asyncio.gather(
#         foo(1, "Kanaad", 5),
#         foo2(2, "Max", 1)
#     )

#     for task in tasks:
#         print(task)


# asyncio.run(main())

## Synchronization concepts

# 1. Lock
import asyncio

shared_resource = [1,2,3,4,5]
addition_box = []
multiplication_box = []

# asyncio lock
lock = asyncio.Lock()

async def add(lock):
    global shared_resource
    async with lock:
        print("Performing addition oprations")
        for num in shared_resource:
            addition_box.append(num + 10)
        await asyncio.sleep(2)
        print("Addition box filled")

async def multiply(lock):
    global shared_resource
    async with lock:
        print("Performing multiplication operations")
        for num in shared_resource:
            multiplication_box.append(num * 10)
        await asyncio.sleep(5)
        print("Multiplication box filled")

async def main():
    lock = asyncio.Lock()
    await asyncio.gather(
        * (add(lock) for _ in range(2)),
        *(multiply(lock) for _ in range(2))  
    )


asyncio.run(main())

#2. Semaphore

# import asyncio

# shared_resource = [1,2,3,4,5]
# addition_box = []
# multiplication_box = []

# async def add(semaphore):
#     global shared_resource
#     async with semaphore:
#         print("Performing addition oprations")
#         for num in shared_resource:
#             addition_box.append(num + 10)
#         await asyncio.sleep(2)
#         print("Addition box filled")

# async def multiply(semaphore):
#     global shared_resource
#     async with semaphore:
#         print("Performing multiplication operations")
#         for num in shared_resource:
#             multiplication_box.append(num * 10)
#         await asyncio.sleep(5)
#         print("Multiplication box filled")

# async def main():
#     semaphore = asyncio.Semaphore(2)
#     await asyncio.gather(*(add(semaphore)for _ in range(2)),
#                          *(multiply(semaphore)for _ in range(2)))

# asyncio.run(main()) 