from datetime import datetime, timedelta

# --- 1. THE LOGIC ---
def get_sessions(events):
    sorted_events = sorted(events, key=lambda x: x['timestamp'])
    sessions = []
    current_session = []
    
    for event in sorted_events:
        event_time = datetime.fromisoformat(event['timestamp'])
        
        if not current_session:
            current_session.append(event)
        else:
            last_event_time = datetime.fromisoformat(current_session[-1]['timestamp'])
            time_gap = event_time - last_event_time
            
            if time_gap > timedelta(minutes=30):
                sessions.append(current_session)
                current_session = [event]
            else:
                current_session.append(event)
    
    if current_session:
        sessions.append(current_session)
        
    return sessions

# --- 2. THE TEST DATA ---
events = [
    {"eventType": "home", "timestamp": "2026-01-13T10:00:00"},
    {"eventType": "product", "timestamp": "2026-01-13T10:05:00"}, 
    {"eventType": "details", "timestamp": "2026-01-13T10:06:30"}, 
    # Session 1: 10:00 to 10:06:30 (Duration: 6 min 30 sec)
    
    {"eventType": "cart", "timestamp": "2026-01-13T12:00:00"}  
    # Session 2: 12:00 to 12:00 (Duration: 0 sec - Single page visit)
]

# --- 3. EXECUTION & CALCULATION ---
print("--- Session Duration Analysis ---")
user_sessions = get_sessions(events)

for i, session in enumerate(user_sessions):
    # Get start and end times
    start_time = datetime.fromisoformat(session[0]['timestamp'])
    end_time = datetime.fromisoformat(session[-1]['timestamp'])
    
    # Calculate duration
    duration = end_time - start_time
    
    print(f"\nSession {i+1}:")
    print(f" - Events: {len(session)}")
    print(f" - Start:  {start_time.strftime('%H:%M:%S')}")
    print(f" - End:    {end_time.strftime('%H:%M:%S')}")
    print(f" - DURATION: {duration}")