from os import system, popen
from asyncio import run
from components import CreateTaskComputer, LookForIPLocal


async def main():
    ips: list[str] = LookForIPLocal().get_ips_list()
    # ip: str = "192.168.31.78"
    for ip in ips:
        await CreateTaskComputer(ip).start_task()
    return "Good for you!"

if __name__ == '__main__':
    # run(main())
    print(popen("ssh > /dev/null").read())