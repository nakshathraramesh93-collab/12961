import requests
from datetime import datetime

NOTIF_URL = "http://4.224.186.213/evaluation-service/notifications"


MANUAL_POSTMAN_TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJNYXBDbGFpbXMiOnsiYXVkIjoiaHR0cDovLzIwLjI0NC41Ni4xNDQvZXZhbHVhdGlvbi1zZXJ2aWNlIiwiZW1haWwiOiJkdXJnYWRldmkxNjExMDVAZ21haWwuY29tIiwiZXhwIjoxNzgxNjgyMzY0LCJpYXQiOjE3ODE2ODE0NjQsImlzcyI6IkFmZm9yZCBNZWRpY2FsIFRlY2hub2xvZ2llcyBQcml2YXRlIExpbWl0ZWQiLCJqdGkiOiJiZWNjNTcwYS1hNzE4LTRjYzUtYmNjNy1iN2VhZDIyZTQ1YmQiLCJsb2NhbGUiOiJlbi1JTiIsIm5hbWUiOiJkdXJnYSBkZXZpIiwic3ViIjoiMjQ3ZGI5NmItNjU5ZS00NmRkLThkZTYtOWIwNTUyNmIwNDg1In0sImVtYWlsIjoiZHVyZ2FkZXZpMTYxMTA1QGdtYWlsLmNvbSIsIm5hbWUiOiJkdXJnYSBkZXZpIiwicm9sbE5vIjoiMTI5MjQiLCJhY2Nlc3NDb2RlIjoianVGcGh2IiwiY2xpZW50SUQiOiIyNDdkYjk2Yi02NTllLTQ2ZGQtOGRlNi05YjA1NTI2YjA0ODUiLCJjbGllbnRTZWNyZXQiOiJTSE5WQ2tmcmVlaFZaWWJEIn0.PnA82fTIRoGci5-ipE8tIwr0NntZxQHlCuw5pjzAsrU"


TYPE_WEIGHTS = {
    "Placement": 3,
    "Result": 2,
    "Event": 1
}

def fetch_notifications(token):
    print("[1/2] Connecting to notification server stream using fresh Postman token...")
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    try:
        response = requests.get(NOTIF_URL, headers=headers, timeout=10)
        response.raise_for_status()
        
        data = response.json()
        notifications = data.get("notifications", [])
        print(f" -> Success! Pulled {len(notifications)} records from server dataset.")
        return notifications
    except requests.exceptions.RequestException as e:
        print(f" -> API Connection Failed: {e}")
        return []

def sorting_key_strategy(notification):
    notif_type = notification.get("Type")
    weight = TYPE_WEIGHTS.get(notif_type, 0)
    ts_str = notification.get("Timestamp")
    try:
        dt = datetime.strptime(ts_str, "%Y-%m-%d %H:%M:%S")
    except (ValueError, TypeError):
        dt = datetime.min
    return (weight, dt)

# =========================================================================
# 3. PIPELINE RUNTIME EXECUTION
# =========================================================================

if __name__ == "__main__":
    print("=" * 75)
    print("        CAMPUS NOTIFICATION PROCESSING ENGINE - RUNNING")
    print("=" * 75)
    
    raw_list = fetch_notifications(MANUAL_POSTMAN_TOKEN)
    print("-" * 75)
    
    if raw_list:
        print("[2/2] Running sorting algorithm logic parameters for Top 10 rows...")
        top_10_items = sorted(raw_list, key=sorting_key_strategy, reverse=True)[:10]
        print("-" * 75)
        
        print(f"\n--- STAGE 1 OUTPUT VERIFICATION: PRIORITY INBOX TOP 10 ---")
        print(f"{'Rank':<4} | {'Category':<10} | {'Timestamp':<19} | {'Notification Message Details'}")
        print("-" * 90)
        for idx, item in enumerate(top_10_items, 1):
            print(f"{idx:<4} | {item.get('Type', 'N/A'):<10} | {item.get('Timestamp', 'N/A'):<19} | {item.get('Message', 'No message content available')}")
        print("-" * 90)
    else:
        print("\n[!] Process aborted: Data records could not be fetched.")
        
    print("\n=== SYSTEM ENGINE SEQUENCING COMPLETED ===")