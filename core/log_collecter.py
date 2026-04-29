# def collector():
#     logs=[]

#     with open("logs/logs.txt",'r') as file:
#         for log in file:
#             logs.append(log)
    
#     return logs

# sample=[]
# sample=collector()
# for i in sample:
#     print(i)

import json
from config.settings import settings

class collector:
    def __init__(self):
        self.log_sources=settings.LOG_SOURCES

    def read_logs(self,source_name):
        file_path=self.log_sources.get(source_name)

        if not file_path:
            print(f"NO log sorce found for {source_name}")
            return []
        try:
            with open(file_path,"r") as file:
                return json.load(file)
        except Exception as e:
            print(f"Error reading {source_name} : {e}")
            return []
    def normalize_log(self,log,source):
        if source == "firewall":
            return{
                "timestamp" : log.get("timestamp"),
                "source": "network",
                "ip": log.get("ip"),
                "event": log.get("event"),
                "port" : log.get("port")
            }
        elif source == "web":
             return {
                "timestamp": log.get("timestamp"),
                "source": "web",
                "ip": log.get("ip"),
                "url": log.get("url")
            }
        elif source == "auth":
            return {
                "timestamp": log.get("timestamp"),
                "source": "auth",
                "ip": log.get("ip"),
                "event": log.get("status")
            }

        return {}
    
    def collect_all_logs(self):
        all_logs=[]

        for source in self.log_sources:
            logs = self.read_logs(source)

            for log in logs:
                normalized=self.normalize_log(log,source)
                if normalized:
                    all_logs.append(normalized)

        return all_logs
        
