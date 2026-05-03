import time
from datetime import datetime

class IncidentManager:
    def __init__(self):
        self.incidents = {}  # Source of Truth
        self.signal_log = [] # Data Lake
        self.processed_count = 0

    def ingest_signal(self, component_id, severity, message):
        self.processed_count += 1
        
        # 1. DATA LAKE: Store every raw signal (Audit Log)
        self.signal_log.append({"id": component_id, "time": datetime.now()})

        # 2. DEBOUNCING: If component is already 'OPEN', don't create a new ticket
        if component_id in self.incidents and self.incidents[component_id]["status"] == "OPEN":
            self.incidents[component_id]["link_count"] += 1
            return "Linked to existing incident"

        # 3. WORKFLOW ENGINE: Create New Incident
        self.incidents[component_id] = {
            "status": "OPEN",
            "severity": severity,
            "start_time": time.time(),
            "link_count": 1,
            "rca": None
        }
        return "New Incident Created"

    def close_incident(self, component_id, rca_text):
        # 4. MANDATORY RCA CHECK
        if not rca_text or len(rca_text) < 10:
            return "REJECTED: RCA missing or too short!"

        if component_id in self.incidents:
            target = self.incidents[component_id]
            target["status"] = "CLOSED"
            target["end_time"] = time.time()
            target["rca"] = rca_text
            
            # 5. MTTR CALCULATION
            mttr = target["end_time"] - target["start_time"]
            return f"Closed. MTTR: {round(mttr, 2)} seconds"
        
        return "Incident not found"

# --- SIMULATION (The "Creative" Part) ---
if __name__ == "__main__":
    ims = IncidentManager()
    
    print("🚀 Simulating 10,000 signals for 'DATABASE_01'...")
    for _ in range(10000):
        ims.ingest_signal("DATABASE_01", "P0", "Connection Timeout")
    
    print(f"✅ Simulation Done!")
    print(f"Total Signals: {ims.processed_count}")
    print(f"Incidents Created: {len(ims.incidents)} (Proof of Debouncing!)")