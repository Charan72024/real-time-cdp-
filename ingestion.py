from identity import resolve_identity, profile_store

def ingest_profile(data):
    profile_id = resolve_identity(data["identityMap"]) # Find WHO this is.
    profile_store[profile_id].update(data["attributes"]) # Update the profile with the attributes.
    return profile_id

def ingest_event(data):
    profile_id = resolve_identity(data["identityMap"]) # Find WHO this is.
    # Ensure "events" key exists in case profile was created just now or modified improperly (defensive)
    # Though resolve_identity creates it.
    if "events" not in profile_store[profile_id]:
         profile_store[profile_id]["events"] = []
    
    profile_store[profile_id]["events"].append(data)
    return profile_id
