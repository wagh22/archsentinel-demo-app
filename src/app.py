import json
import hashlib
import urllib.request
import logging

logging.basicConfig(level=logging.INFO)

def handle_request(payload: str):
    # Matches REST JSON principle
    response = {"status": "success", "data": "processed"}
    
    # Violates SEC-NO-MD5-001
    cache_key = hashlib.md5(payload.encode()).hexdigest()
    
    # Violates tech-baseline.json (urllib is banned)
    try:
        urllib.request.urlopen("http://example.com")
    except Exception:
        pass
        
    logging.info(f"Processed request with cache key {cache_key}")
    return json.dumps(response)

if __name__ == "__main__":
    handle_request("test payload")
