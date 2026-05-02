import requests # type: ignore
import time

BASE_URL = "http://127.0.0.1:8000"

def run_assignment_demo():
         
    # 1. Fetch current state
    print("\n[Step 1] Both users fetch the document...")
    doc = requests.get(f"{BASE_URL}/document/101").json()
    initial_version = doc["version"]
    print(f"Current Document Version: {initial_version}")

    # 2. User A updates the document
    print(f"\n[Step 2] User A saves changes using version {initial_version}...")
    resp_a = requests.put(
        f"{BASE_URL}/document/101", 
        json={"content": "User A's New Content", "version": initial_version}
    )
    print(f"User A Status: {resp_a.status_code} (Success)")
    print(f" (Bsai23014): {resp_a.headers.get('Bsai23014')}")

    # 3. User B tries to update using the SAME initial version (which is now stale)
    print(f"\n[Step 3] User B tries to save using version {initial_version}...")
    resp_b = requests.put(
        f"{BASE_URL}/document/101", 
        json={"content": "User B's Overwriting Content", "version": initial_version}
    )
    
    if resp_b.status_code == 409:
        print("RESULT: SUCCESS! System prevented a Lost Update (409 Conflict).")
        print(f"Error Message: {resp_b.json()['detail']}")
    else:
        print(f"RESULT: FAILED. System allowed an overwrite (Status: {resp_b.status_code})")

if __name__ == "__main__":
    run_assignment_demo()