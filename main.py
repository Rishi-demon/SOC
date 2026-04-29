#core
from core.log_collecter import collector
from core.threat_detection import threat_detector
from core.alert_manager import AlertManager
from dashboard.db import Display

#responce
from response.response_engine import ResponseEngine

lc = collector()
th_d = threat_detector()
al_man = AlertManager()
display=Display()

logs=lc.collect_all_logs()

logs = lc.collect_all_logs()
alerts = th_d.analyze_logs(logs)




al_man.process_alerts(alerts)

for alert in alerts:
    print(alert)

re = ResponseEngine()
re.handle_alerts(alerts)
display.display()
