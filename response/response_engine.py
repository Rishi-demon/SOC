from response.auto_ip_block import AutoBlockIp
from response.notify_admin import NotifyAdmin 
from response.logger import Logger
class ResponseEngine:

    def __init__(self):

        self.block=AutoBlockIp()
        self.notify=NotifyAdmin()
        self.loger =Logger()

    def handle_alerts(self,alerts):
        for alert in alerts:
            ip = alert.get("ip")
            if alert["threat"]=="Brute force Attack":

                count= alert.get("count")
            
                if count > 10:
                    severity = "major"
                    self.block.block_ip(ip)
                elif 8<=count <10:
                    severity = "medium"
                    self.block.block_ip(ip)
                elif count<8:
                    severity = "low"
            elif alert["threat"] == "Port Scanning":
                count = len(alert.get("port_scanned"))
                if count >= 20:
                    severity = "major"
                    self.block.block_ip(ip)
                elif 15<=count <20:
                    severity = "medium"
                    self.block.block_ip(ip)
                elif count<15:
                    severity = "low"
                pass
            threat = alert.get("threat")
            msg = f"{threat} | IP : {ip} Action : Blocked & notified"
            self.loger.log_incident(msg)
            self.notify.send_alert(threat,ip,severity)
