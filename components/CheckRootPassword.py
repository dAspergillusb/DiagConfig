from subprocess import Popen, PIPE
from .NoRootPassError import NoRootPassError

class CheckRootPassword:

    def __init__(self, root_pass: str, len_argv: int):
        self.root_pass = root_pass
        self.len_argv = len_argv
        self.__check_root_password()

    def __check_root_password(self) -> bool:
        check_pass: Popen[str] = Popen(
            ["echo", f"'{self.root_pass}'", "|", "sudo", "-S", "ssh"],
            text=True
        )
        stdout, stderr = check_pass.communicate()
        print(f"{stdout=}\n{stderr=}")
        if self.len_argv <= 1:
            raise NoRootPassError("There in needed 'root_password' parameter! (like root_password=root_password)")
        if f"{stdout}".find('no password was provided') != -1:
            raise NoRootPassError("The input password is not correct!")
        return True