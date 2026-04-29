import os

class Logger:
    def __init__(self):
        dir = os.path.dirname(os.path.dirname(__file__))
        self.path = os.path.join(dir,"logs","response.log")

    def log_incident(self,msg):
        
        with open(self.path, "a") as file:
            file.write("[ALERTS] "+msg+"\n")