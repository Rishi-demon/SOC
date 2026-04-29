import json
import os

class AlertManager:
    def __init__(self):
        self.alerts=[]
        base_dir=os.path.dirname(os.path.dirname(__file__))
        self.log_path=os.path.join(base_dir,"logs","alerts.log")

    def add_alerts(self,new_alerts):
        self.alerts.extend(new_alerts)
    
    def save_alerts(self):
        try :
            # "a" for appending
            with open(self.log_path,"a") as file:
                for alert in self.alerts :
                    #json.dumps to covvert dict to string to write to file
                    file.write(json.dumps(alert)+"\n")
        except Exception as e:
            print(f"Error saving alerts: {e}")

    def process_alerts(self,new_alerts):
        self.add_alerts(new_alerts)
        self.save_alerts()

    # so in main.py we can directley call this to process all the new logs
    #alert_manager.process_alerts(alerts)
