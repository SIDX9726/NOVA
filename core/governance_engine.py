import time 

def record_decision(tender_id, decision, reason):
    return {
        "tender_id": tender_id,
        "decision": decision,
        "reason": reason,
        "timestamp": time.time()
    }
