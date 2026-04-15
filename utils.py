import requests
from datetime import datetime
import database as db

API_KEY = "YOUR_FAST2SMS_API_KEY"

def build_message(user,lat,lon):
    return f"""
🚨 ACCIDENT ALERT 🚨
User: {user}
Location: {lat},{lon}
Time: {datetime.now()}
https://maps.google.com/?q={lat},{lon}
HELP IMMEDIATELY!
"""

def send_sms(user_id,user_name,contacts,lat,lon):
    url = "https://www.fast2sms.com/dev/bulkV2"

    message = build_message(user_name,lat,lon)

    headers = {
        "authorization": API_KEY,
        "Content-Type": "application/json"
    }

    results=[]

    for c in contacts:
        payload = {
            "sender_id":"FSTSMS",
            "message":message,
            "language":"english",
            "route":"q",
            "numbers":c["phone"]
        }

        try:
            res = requests.post(url,json=payload,headers=headers).json()
            status = "Sent" if res.get("return") else "Failed"
        except:
            status = "Error"

        db.log_sms(user_id,c["name"],c["phone"],message)

        results.append((c["name"],status))

    return results
