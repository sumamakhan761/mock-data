import requests
import json
import subprocess
import time
import sys

print("=== STARTING SIMULATOR VERIFICATION ===")

# Start the mock server as a background subprocess
# Using sys.executable to ensure we use the same Python environment
server_process = subprocess.Popen(
    [sys.executable, "mock_data/meta_api_simulator.py"],
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True
)

# Wait a second for the server to spin up
time.sleep(1.5)

BASE_URL = "http://localhost:5000/v18.0"

try:
    # 1. Test Root/Health Check
    print("\n1. Testing Server Health...")
    r = requests.get("http://localhost:5000/health")
    print(f"Status: {r.status_code}")
    print(r.json())

    # 2. Test Campaigns
    print("\n2. Fetching Campaigns...")
    r = requests.get(f"{BASE_URL}/act_12345/campaigns")
    print(f"Status: {r.status_code}")
    campaigns = r.json().get("data", [])
    print(f"Loaded {len(campaigns)} campaigns.")
    for c in campaigns:
        print(f" - {c['name']} (Objective: {c['objective']})")

    # 3. Test Disapproved Ads
    print("\n3. Checking for Disapproved Ads...")
    r = requests.get(f"{BASE_URL}/act_12345/ads")
    ads = r.json().get("data", [])
    disapproved = [a for a in ads if a["status"] == "DISAPPROVED"]
    print(f"Found {len(disapproved)} disapproved ads.")
    for a in disapproved:
        print(f" - WARNING: Ad '{a['name']}' is {a['status']} due to policy violation.")

    # 4. Test Ad Comments Sentiment
    print("\n4. Reading Comments for Ad 349509876001...")
    r = requests.get(f"{BASE_URL}/349509876001/comments")
    comments = r.json().get("data", [])
    print(f"Fetched {len(comments)} comments.")
    for c in comments:
        print(f" - [{c['sentiment'].upper()}] User comment: '{c['text']}'")

    # 5. Test Landing Page Check (Looking for 500 error page)
    print("\n5. Checking Landing Pages Health...")
    r = requests.get("http://localhost:5000/landing-pages")
    pages = r.json().get("data", [])
    for p in pages:
        status_tag = "[CRITICAL ERROR (500)]" if p['status_code'] == 500 else "[OK]"
        speed_tag = "[SLOW LOAD]" if p['load_time_seconds'] > 5 else "[FAST]"
        print(f" - URL: {p['url']} | Status: {p['status_code']} ({status_tag}) | Load Time: {p['load_time_seconds']}s ({speed_tag})")

    print("\n=== VERIFICATION SUCCESSFUL ===")

except Exception as e:
    print(f"\n[ERROR] Error connecting to mock server: {e}")

finally:
    # Always clean up and terminate the server process
    print("\nStopping simulated API server...")
    server_process.terminate()
    server_process.wait()
    print("Simulator server stopped.")
