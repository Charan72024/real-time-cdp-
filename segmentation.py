# segmentation.py
from datetime import datetime, timedelta
from identity import profile_store

def abandoned_browsers_timed():
    audience = []
    
    # 1. Define the "Wait Period" (e.g., 30 Minutes)
    wait_period = timedelta(minutes=30)
    current_time = datetime.now()

    for profile_id, profile in profile_store.items():
        events = profile.get("events", [])
        
        has_purchased = any(e.get("eventType") == "purchase" for e in events)
        
        # If they bought it, ignore them immediately
        if has_purchased:
            continue

        # Check the VIEWS
        for e in events:
            if e.get("eventType") == "productView":
                # Parse the string timestamp back into a datetime object
                event_time_str = e.get("timestamp")
                
                # Defensive: Handle missing timestamps
                if not event_time_str: 
                    continue
                    
                event_time = datetime.fromisoformat(event_time_str)
                
                # THE LOGIC: Is the event older than 30 mins?
                time_diff = current_time - event_time
                
                if time_diff > wait_period:
                    audience.append(profile_id)
                    break # Found a valid abandonded event, add user and move on

    return audience