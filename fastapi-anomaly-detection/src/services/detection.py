from typing import List

from matplotlib.pyplot import flag
from models.anomaly import Anomaly
from rules.predefined_rules import flag_suspicious_pharmacy, flag_suspicious_supplier, flag_suspicious_brand

def detect_anomalies(data: List[dict]) -> List[Anomaly]:
    anomalies = []
    
    for entry in data:
        if flag_suspicious_pharmacy(entry):
            anomalies.append(Anomaly(flag_suspicious_pharmacy="pharmacy", entity_id=entry['id'], reason="Suspicious activity detected"))
        if flag_suspicious_supplier(entry):
            anomalies.append(Anomaly(flag_suspicious_supplier="supplier", entity_id=entry['id'], reason="Suspicious activity detected"))
        if flag_suspicious_brand(entry):
            anomalies.append(Anomaly(flag_suspicious_brand="brand", entity_id=entry['id'], reason="Suspicious activity detected"))

    return anomalies