from config.settings import settings
class threat_detector:
    def __init__(self):
        self.bf_threshold = settings.ALERTS.get("brute_force_threshold",5)
        self.scan_threshold = settings.ALERTS.get(" port_scan_threshold",10)

    def bf_detect(self,logs):
        failed_attemps={}
        alerts=[]

        for log in logs:
            if(log["source"]=="auth" and  log["event"]=="failed"):
                s_ip=log["ip"]

                #increment
                if s_ip not in failed_attemps:
                    failed_attemps[s_ip]=0

                failed_attemps[s_ip]+=1

                if(failed_attemps[s_ip] == self.bf_threshold):
                    alerts.append({
                        "ip":s_ip,
                        "threat":"Brute force Attack",
                        "count": failed_attemps[s_ip]
                    })
        return alerts
    
    def analyze_logs(self,logs):
        alerts = []

        alerts.extend(self.bf_detect(logs))
        alerts.extend(self.scan_detector(logs))

        return alerts
    def scan_detector(self, logs):
        ips_port = {}
        alerts = []

        for log in logs:
            if log.get("source") == "network" and log.get("event") == "connection_attempt":
                ip = log.get("ip")
                port = log.get("port")
                if ip not in ips_port:
                    ips_port[ip] = set()

                ips_port[ip].add(port)

                if len(ips_port[ip]) == self.scan_threshold:
                    alerts.append({
                        "ip": ip,
                        "threat": "Port Scanning",
                        "port_scanned": list(ips_port[ip])
                    })

        return alerts   
                






