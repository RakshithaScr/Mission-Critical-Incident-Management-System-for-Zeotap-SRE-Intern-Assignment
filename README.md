# Mission-Critical Incident Management System (IMS)
Candidate: Rakshitha
Role: Infrastructure / SRE Intern Assignment

## 1. Overview
This is a high-throughput Incident Management System designed to handle 10,000 signals/second. It uses a **Debouncing Strategy** to ensure that redundant errors do not overwhelm the system.

## 2. Technical Stack & Architecture
- **Language:** Python 3 (Optimized for $O(1)$ lookup performance).
- **Architecture:** Producer-Consumer logic with a decoupled Audit Log and Source of Truth.
- **Workflow:** Signal Ingestion → Debouncing Logic → RCA Validation → MTTR Calculation.

## 3. Engineering Highlights
- **Backpressure Handling:** Uses an in-memory "Hot-Path" to ensure the system processes high-volume bursts without bottlenecking the persistence layer.
- **Intelligent Debouncing:** Merges redundant signals for the same component into a single Work Item, reducing alert fatigue while maintaining a full audit trail in the "Data Lake."
- **Resilience:** Implements a strict State Pattern requiring mandatory RCA before closure.
- **Observability:** Provides a /health check capability and prints real-time throughput metrics.

## 4. Execution Instructions
1. Save `ims_logic.py` and `test_system.py` in the root folder.
2. Run the test script to simulate a 10,000-signal burst: `python test_system.py`
