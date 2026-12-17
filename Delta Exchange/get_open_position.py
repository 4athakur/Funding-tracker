import requests
import time,os,json
import hmac
import hashlib
from dotenv import load_dotenv
load_dotenv()


API_KEY = os.getenv('de_amit_api_key')
API_SECRET =os.getenv("de_amit_api_key_secret")
BASE_URL = "https://api.india.delta.exchange"


# ==============================
# GENERATE AUTHENTICATION
# ==============================


def generate_headers(method, path, query_string="", body=""):


    timestamp = str(int(time.time()))


    signature_data = (
        method
        + timestamp
        + path
        + query_string
        + body
    )


    signature = hmac.new(
        API_SECRET.encode("utf-8"),
        signature_data.encode("utf-8"),
        hashlib.sha256
    ).hexdigest()


    headers = {
        "api-key": API_KEY,
        "timestamp": timestamp,
        "signature": signature,
        "Content-Type": "application/json",
        "Accept": "application/json"
    }


    return headers




# ==============================
# GET ALL OPEN POSITIONS
# ==============================


def get_open_positions():


    method = "GET"
    path = "/v2/positions/margined"


    headers = generate_headers(method, path)


    try:
        response = requests.get(
            BASE_URL + path,
            headers=headers,
            timeout=15
        )


        response.raise_for_status()


        data = response.json()


        if not data.get("success"):
            print("API Error:")
            print(json.dumps(data, indent=4))
            return []


        positions = data.get("result", [])


        if isinstance(positions, dict):
            positions = [positions]


        # Filter positions with non-zero size
        open_positions = [
            position
            for position in positions
            if float(position.get("size") or 0) != 0
        ]


        return open_positions


    except requests.exceptions.RequestException as e:
        print("Request Error:", e)
        return []




# ==============================
# MAIN
# ==============================


if __name__ == "__main__":


    positions = get_open_positions()


    if positions:


        print("\n========== OPEN POSITIONS ==========\n")


        print(json.dumps(
            positions,
            indent=4
        ))
        print("\nTotal Open Positions:", len(positions))
    else:
        print("No open positions found or API request failed.")

