import sys
import requests

# 1. Validate Command-Line Arguments
if len(sys.argv) != 2:
    sys.exit("Missing command-line argument")

try:
    n = float(sys.argv[1])
except ValueError:
    sys.exit("Command-line argument is not a number")

# 2. Query CoinCap v3 API
# IMPORTANT: Replace 'YourApiKey' with your actual API key from https://coincap.io/
API_KEY = "033d7b7eb1ec8082eeb8ca85df62468444fad57a605fa61c8f64de43007c5f6a"
url = f"https://rest.coincap.io/v3/assets/bitcoin?apiKey={API_KEY}"

try:
    response = requests.get(url)
    response.raise_for_status() # Raises error for 4xx/5xx responses
    data = response.json()

    # 3. Parse Data
    # CoinCap v3 structure: {"data": {"priceUsd": "...", ...}}
    price_usd = float(data["data"]["priceUsd"])

    # 4. Calculate and Output
    cost = n * price_usd
    print(f"${cost:,.4f}")

except requests.RequestException:
    sys.exit("Request error")
except (KeyError, ValueError):
    sys.exit("Error parsing API response")
