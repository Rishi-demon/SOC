class AutoBlockIp:
    def __init__(self):
        self.block_ips=set()

    def block_ip(self,ip):
        if ip not in self.block_ips:
            self.block_ips.add(ip)

            print(ip," : blocked")

        else:

            print(ip," : already blocked")