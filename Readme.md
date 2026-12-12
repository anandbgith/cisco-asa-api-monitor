# Cisco ASA Device Monitor

A lightweight Python script that connects to a Cisco Adaptive Security Appliance (ASA) via its REST API to retrieve and display general system and hardware monitoring details.

## Features
* **Secure Input:** Prompts for the firewall IP address, username, and hidden password at runtime without hardcoding sensitive details.
* **Clean JSON Output:** Formats the API response into readable, indented JSON.
* **Error Handling:** Gracefully handles invalid credentials, unreachable hosts, and self-signed SSL certificate warnings.

## Prerequisites
* Python 3.6 or higher
* Cisco ASA with the REST API agent enabled and configured
* User account with appropriate privileges to query `/api/monitoring/device`

## Installation

1. Clone this repository or download the files:
   ```bash
   git clone https://github.com/anandbgith/cisco-asa-api-monitor.git
   cd cisco-asa-api-monitor
   ```

2. Install the required dependency:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the script from your terminal and follow the prompts:

```bash
python RESTCONF-asa_monitor.py
```

## Disclaimer
This script disables SSL certificate verification (`verify=False`) to accommodate self-signed certificates commonly used on local lab firewalls. For production environments, consider configuring valid SSL certificates and enabling verification.
