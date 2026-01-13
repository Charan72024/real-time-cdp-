# main.py
from ingestion import ingest_profile, ingest_event
from sample_data import profile_data, event_old, event_recent
from segmentation import abandoned_browsers_timed

# 1. Ingest Data
ingest_profile(profile_data)

print("--- Ingesting Events ---")
ingest_event(event_old)    # Happened 1 hour ago
ingest_event(event_recent) # Happened 5 mins ago

# 2. Run Timed Segmentation
audience = abandoned_browsers_timed()

print(f"\nTarget Audience (Must be > 30 mins ago): {len(audience)} users found.")
# We expect ONLY the 'Old' user here. The 'Recent' user is ignored.