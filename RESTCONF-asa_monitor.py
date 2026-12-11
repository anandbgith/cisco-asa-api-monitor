import json
from getpass import getpass
import requests
from requests.auth import HTTPBasicAuth
import urllib3

# Suppress SSL warnings for self-signed firewall certificates
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def get_asa_device_details():
    # Gather connection details securely
    asa_ip = input("Enter the Cisco ASA IP address: ").strip()
    asa_username = input("Enter your username: ").strip()
    asa_password = getpass("Enter your password: ")

    asa_url = f"https://{asa_ip}/api/monitoring/device"
    asa_creds = HTTPBasicAuth(username=asa_username, password=asa_password)
    asa_headers = {"Accept": "application/json"}

    try:
        # Send the GET request to the firewall
        response = requests.get(
            url=asa_url,
            auth=asa_creds,
            headers=asa_headers,
            verify=False,
            timeout=10
        )
        
        # Raise an error for bad HTTP status codes (e.g., 401 Unauthorized, 404 Not Found)
        response.raise_for_status()

        # Parse and neatly print the JSON output
        device_details = response.json()
        print("\n--- Cisco ASA Device Details ---")
        print(json.dumps(device_details, indent=4))

    except requests.exceptions.HTTPError as err:
        print(f"\nHTTP Error: {err} (Check your credentials or API permissions)")
    except requests.exceptions.RequestException as err:
        print(f"\nConnection Error: Could not reach the firewall. Details: {err}")

if __name__ == "__main__":
    get_asa_device_details()
