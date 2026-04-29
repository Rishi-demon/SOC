from datetime import datetime
import os

class NotifyAdmin:
    def __init__(self):
        self.alerts=[]
        dir = os.path.dirname(os.path.dirname(__file__))
        self.path=os.path.join(dir,"Logs","incident.log")
        
    def send_alert(self,threat,ip,severity):
        time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        msg= (f"[{time}] [ALERT] {threat} from [{ip}] Threat level: [{severity}]")

        with open(self.path,"a") as file:
            file.write(msg+"\n")


