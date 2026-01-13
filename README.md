# Real-Time CDP (Customer Data Platform) POC

## Overview
This project simulates a Real-Time CDP capable of ingestion, identity resolution, segmentation, and activation.

## Features
* **Identity Resolution:** Stitches anonymous cookies (ECID) with known emails.
* **Real-Time API:** Flask server running on port 5001.
* **Personalization:** Frontend changes background color based on User Loyalty Tier (Gold/Standard).
* **Analytics:** Sessionization logic to track user visit duration.

## How to Run
1. Install dependencies: `pip install -r requirements.txt`
2. Start the server: `python server.py`
3. Open `index.html` in your browser.
