import requests


r = requests.get('https://www.python.org')
r.status_code

riot_id = "LONMEMAYTHOM%230101"
url = f"https://api.tracker.gg/api/v2/valorant/standard/profile/riot/{riot_id}"

response = requests.get(url)
data = response.json()

kd = data["data"]["segments"][0]["stats"]["kdration"]["displayValue"]
print("K/D Ratio: ", kd)