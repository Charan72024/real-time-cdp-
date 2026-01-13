import csv
from identity import profile_store

def export_audience(audience, filename): # Opens the file connection
    with open(filename, "w", newline="") as f:
        # Step 2: Write the Column Headers
        # These are the labels your marketing team needs.
        writer = csv.writer(f)
        writer.writerow(["ProfileID", "Email", "Loyalty"])
# Step 3: Loop through the chosen few (The Audience)
        for pid in audience:
            # Look up the full data for this ID
            profile = profile_store.get(pid, {})
            # extract the specific fields needed for marketing
            identities = profile.get("identities", {})
            # Step 4: Write the Row
            # Notice the use of .get() - this prevents crashes if data is missing.
            writer.writerow([
                pid,
                identities.get("email"), # "Send the email here"
                profile.get("loyaltyTier") # "Hi [Gold] Member!"
            ])
