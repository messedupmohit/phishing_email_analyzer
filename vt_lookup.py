import requests
import base64

API_KEY = "VIRUSTOTAL_API_KEY_HERE"

def check_url_vt(url):
    url_id = base64.urlsafe_b64encode(url.encode()).decode().strip("=")
    headers = {
        "x-apikey": API_KEY
    }

    response = requests.get(
        f"https://www.virustotal.com/api/v3/urls/{url_id}",
        headers=headers
    )

    if response.status_code != 200:
        return None

    data = response.json()
    stats = data["data"]["attributes"]["last_analysis_stats"]

    return stats
