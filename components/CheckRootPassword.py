from os import popen
from .NoRootPassError import NoRootPassError

class CheckRootPassword:

    def __init__(self, root_pass: str, len_argv: int):
        self.root_pass = root_pass
        self.len_argv = len_argv
        self.__check_root_password()

    def __check_root_password(self) -> bool:
        check_pass: str = popen(f"echo '{self.root_pass}' | sudo -S ssh").read()
        print(f"{check_pass=}")
        if self.len_argv <= 1:
            raise NoRootPassError("There in needed 'root_password' parameter! (like root_password=root_password)")
        if check_pass.find('no password was provided') != -1:
            raise NoRootPassError("The input password is not correct!")
        return True