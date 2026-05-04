from os import popen, system
from ipaddress import ip_network

class LookForIPLocal:

    def __init__(self, root_pass: str) -> None:
        package_manager: str = "apt" if "not found" in popen("dnf > /dev/null").read() else "dnf"
        if "not found" in popen("sshpass > /dev/null"):
            system(f"echo {root_pass} | sudo -S {package_manager} install -y sshpass")
        if "not found" in popen("nmap > /dev/null"):
            system(f"echo '{root_pass}' | sudo -S {package_manager} install -y nmap")
        if "not found" in popen("nmcli > /dev/null"):
            system(f"echo '{root_pass}' | sudo -S {package_manager} install -y nmcli")
        ip_address_local = popen("nmcli -p device show | grep IP4.ADDRESS").read().split()[1]
        _ip_network = ip_network(f"{ip_address_local}", False)
        self.net_address = _ip_network.network_address
        self.mask = f"{_ip_network.netmask:b}".count("1")
        self.hostname: str = popen("hostname").readline().strip()

    def __search_ips(self) -> list[str]:
        print("Checking ip addresses in local network...")
        result = popen(f"nmap -sP {self.net_address}/{self.mask}").read()
        print("Done!")
        return result.split("\n")[3:-1]

    def get_ips_list(self) -> list[str]:
        nmap_data = self.__search_ips()
        ip_list: list[str] = []
        for string in nmap_data:
            if self.hostname not in string and f"{self.net_address}"[:8] in string:
                ip_list.append(string.split()[-1])
        return ip_list


if __name__ == '__main__':
    print(LookForIPLocal().get_ips_list())
    # print(system("nmap > /dev/null"))

