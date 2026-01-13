from datetime import datetime, timedelta

def get_sessions(events):
    # 1. Sort events by time (Crucial step!)
    # We assume 'timestamp' is in ISO format
    sorted_events = sorted(events, key=lambda x: x['timestamp'])
    
    sessions = []
    current_session = []
    
    # 2. Iterate through events
    for event in sorted_events:
        event_time = datetime.fromisoformat(event['timestamp'])
        
        if not current_session:
            # Start the first session
            current_session.append(event)
        else:
            # Get time of the PREVIOUS event in this session
            last_event_time = datetime.fromisoformat(current_session[-1]['timestamp'])
            
            # Calculate the gap
            time_gap = event_time - last_event_time
            
            # 3. Check the 30-minute rule
            if time_gap > timedelta(minutes=30):
                # Gap is too big -> Close old session, start new one
                sessions.append(current_session)
                current_session = [event]
            else:
                # Gap is small -> Add to current session
                current_session.append(event)
    
    # Don't forget to save the last session!
    if current_session:
        sessions.append(current_session)
        
    return sessions