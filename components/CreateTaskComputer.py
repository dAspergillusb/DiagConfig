from asyncio import sleep, create_subprocess_shell
from asyncio.subprocess import PIPE
from os import system
from typing import Generator


class CreateTaskComputer:

    def __init__(self, root_pass: str, ip: str) -> None:
        self.root_pass = root_pass
        self.ip = ip
        self.task_complete: list[bool] = [False for _ in range(5)]

    def __await__(self) -> Generator[bool, None, bool]:
        while not all(self.task_complete):
            yield False
            sleep(5)
        return True

    async def __create_command(self, command: str, number: int) -> str:
        process = await create_subprocess_shell(
            cmd=command,
            stdout=PIPE,
            stderr=PIPE
        )
        stdout, stderr = await process.communicate()
        print(f"task {number}:", stdout, stderr)
        self.task_complete[number - 1] = True
        return f"Task {number} has finished!"

    async def __prepare_task(self) -> None:
        await self.__create_command(
            command=f"scp root@{self.ip} components/scripts/admin_public_key.pem",
            number=1
        )
        await self.__create_command(
            command=f"scp root@{self.ip} components/scripts/Veyon.conf",
            number=2
        )
        await self.__create_command(
            f"scp root@{self.ip} components/scripts/connection",
            number=3
        )
        await self.__create_command(
            f"sshpass -p {self.root_pass}  scp root@{self.ip} components/scripts/configall.sh",
        number=4
        )

    async def __execute_generally_task(self) -> str:
        result = await self.__create_command(
            command=f"sshpass -p {self.root_pass} ssh root@{self.ip} sh configall.sh",
            number=5
        )
        return result


    async def start_task(self):
        await self.__prepare_task()
        await self.__execute_generally_task()


