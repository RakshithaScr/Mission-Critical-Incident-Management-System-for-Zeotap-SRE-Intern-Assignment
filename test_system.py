from ims_logic import IncidentManager

def run_stress_test():
    ims = IncidentManager()
    
    print("--- STARTING MISSION-CRITICAL TEST ---")
    
    # Simulating 10,000 signals hitting the system
    component = "RDBMS_SERVER_01"
    print(f"📥 Ingesting 10,000 signals for {component}...")
    
    for i in range(10000):
        ims.ingest_signal(component, "P0", "Connection Timeout")
        
    print(f"✅ Finished ingestion.")
    print(f"📊 Total signals in Data Lake: {len(ims.signal_log)}")
    print(f"🎫 Total Work Items created: {len(ims.incidents)}")
    
    # Testing the Close workflow
    print("\n--- TESTING WORKFLOW CLOSURE ---")
    result = ims.close_incident(component, "Fixed the database connection pool leak.")
    print(f"📝 Result: {result}")

if __name__ == "__main__":
    run_stress_test()