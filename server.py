from flask import Flask, request, jsonify
from flask_cors import CORS
from ingestion import ingest_event, ingest_profile
from identity import profile_store
from sample_data import profile_data

app = Flask(__name__)
CORS(app)

# Load VIP Data
print("Loading VIP Profile Data...")
ingest_profile(profile_data) 

@app.route('/ingest', methods=['POST'])
def receive_event():
    data = request.json
    print(f"\n[SERVER] Received Event: {data['eventType']}")
    
    # 1. Ingest
    profile_id = ingest_event(data)
    
    # 2. Lookup Profile
    current_profile = profile_store.get(profile_id, {})
    
    # --- THE FIX (Your Code) ---
    # Attributes are at the root level because of .update()
    tier = current_profile.get("loyaltyTier", "Standard")
    
    print(f"DEBUG: Found Tier: {tier}") # Added debug print to verify

    return jsonify({
        "status": "success", 
        "loyaltyTier": tier 
    })

if __name__ == '__main__':
    print("Starting CDP Server...")
    # Using Port 5001 to avoid "Zombie Server" issues
    app.run(port=5001, debug=True)