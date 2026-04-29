from dashboard import data_provider
import os

class Display:
    def __init__(self):
        dir=os.path.dirname(os.path.dirname(__file__))
        self.path=os.path.join(dir,"logs","response.log")
    def display(self):
        logs=[]

        try:
            with open(self.path,"r") as file:
                for line in file:
                    line = line.strip()

                    if line:
                        logs.append(line)

        except FileNotFoundError:
            print(f"{self.path} not found")

        
        d = data_provider.dataProvide()
        s= d.extract_summary(logs)
        print("\n"+"="*40)
        print(" SOC DASHBOARD ")
        print("="*40)

        print(f"\n Total Alerts: {s['total_alerts']}")

        print("\n  Threat Detected : ")

        for threat,count in s ["threat_count"].items():
            print(f" - {threat} : {count}")

        print("\n Blocked IPs :")
        for ip in s["blocked_ips"]:
            print(f" - {ip}")

        print("\n" + "="*40)

