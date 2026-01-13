import uuid

# Identity Graph: ID → Profile ID
identity_graph = {}

# Profile Store: Profile ID → Attributes
profile_store = {}

def resolve_identity(identity_map):
    """
    Simulates AEP Identity Stitching
    """
    profile_ids = set()

    for namespace, ids in identity_map.items():
        for item in ids:
            if item["id"] in identity_graph:# Check if we have seen this cookies or IDS Before
                profile_ids.add(identity_graph[item["id"]])

    if profile_ids: # If Found then use the existing IDS
        profile_id = profile_ids.pop()
    else: # Not Found, So Brand New visitor
        profile_id = str(uuid.uuid4()) # Genrate a Random ID for the new visitor
        # Create a Blank Profile for Them
        profile_store[profile_id] = {
            "identities": {},
            "events": []
        }

    # Stitch all identities
    for namespace, ids in identity_map.items(): # Link this Id to a Specific Profile ID
        for item in ids:
            identity_graph[item["id"]] = profile_id
            profile_store[profile_id]["identities"][namespace] = item["id"]

    return profile_id
