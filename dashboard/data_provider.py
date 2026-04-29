import os
class dataProvide:
    def __init__(self):
        dir=os.path.dirname(os.path.dirname(__file__))
        self.path=os.path.join(dir,"logs","response.log")
        
    def read_files(self):
        logs=[]

        try:
            with open(self.path,"r") as file:
                for line in file:
                    line = line.strip()

                    if line:
                        logs.append(line)

        except FileNotFoundError:
            print(f"{self.path} not found")

        return logs
    
    def extract_summary(self,logs):
        total_alerts = 0
        threat_count = {}
        blocked_ips = []

        for log in logs:

            if "[ALERTS]" in log:
                total_alerts += 1

            # Extract threat
                threat_part = log.split("[ALERTS]")[1]
                threat = threat_part.split("|")[0].strip()

            # Count threat
                if threat not in threat_count:
                    threat_count[threat] = 0
                threat_count[threat] += 1

            # Extract IP
                ip_part = log.split("IP :")[1]
                ip = ip_part.split("Action")[0].strip()

            # Store blocked IPs
                if ip not in blocked_ips:
                    blocked_ips.append(ip)

        return {
            "total_alerts": total_alerts,
            "threat_count": threat_count,
            "blocked_ips": blocked_ips
        }