import asyncio

async def async_task(name, delay):
    print(f"任务 {name} started")
    await asyncio.sleep(delay)
    print(f"任务 {name} completed after {delay} seconds")

async def main():
   task1=async_task("文案处理", 2)
   task2=async_task("数据分析", 3)
   await asyncio.gather(task1, task2)

if __name__ == "__main__":
    asyncio.run(main())