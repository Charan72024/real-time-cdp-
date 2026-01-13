# sample_data.py
from datetime import datetime, timedelta

# Helper to get "Now"
now = datetime.now()

profile_data = {
    "identityMap": {
        "email": [{"id": "charan@test.com", "primary": True}]
    },
    "attributes": {
        "name": "Charan Sai",
        "loyaltyTier": "Gold"
    }
}

# SCENARIO 1: The user looked at the shoes 1 hour ago (Should be retargeted)
event_old = {
    "eventType": "productView",
    "product": "Running Shoes",
    "timestamp": (now - timedelta(hours=1)).isoformat(), # 1 Hour ago
    "identityMap": {
        "ECID": [{"id": "ecid-old", "primary": True}],
        "email": [{"id": "charan@test.com"}]
    }
}

# SCENARIO 2: The user JUST looked at the shoes 5 mins ago (Too soon to email)
event_recent = {
    "eventType": "productView",
    "product": "Running Shoes",
    "timestamp": (now - timedelta(minutes=5)).isoformat(), # 5 Mins ago
    "identityMap": {
        "ECID": [{"id": "ecid-recent", "primary": True}],
        "email": [{"id": "other@test.com"}] # Different user for testing
    }
}