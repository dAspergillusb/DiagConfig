from os import system, popen
from sys import argv
from asyncio import run
from components import (
    CreateTaskComputer,
    LookForIPLocal,
    CheckRootPassword
)


async def main():
    root_password: str = argv[1].split("=")[1] if len(argv) > 1 else ""
    CheckRootPassword(root_pass=root_password, len_argv=len(argv))
    ips: list[str] = LookForIPLocal(root_pass=root_password).get_ips_list()
    # ip: str = "192.168.31.78"
    # for ip in ips:
    #     await CreateTaskComputer(ip).start_task()
    return "Good for you!"

if __name__ == '__main__':
    run(main())
    # print(popen("echo 'root' | sudo -S ssh").read())