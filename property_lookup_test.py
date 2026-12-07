import os
import requests

from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv(
    "TERRASCOUT_API_KEY"
)
print("API KEY:", API_KEY)
address = (
    "3601 Pacific Ave Stockton CA"
)

url = (
    "https://api.terrascoutx.com/v1/suggest"
)

response = requests.get(
    url,
    headers={
        "X-Api-Key": API_KEY
    },
    params={
        "q": address,
        "limit": 5
    }
)
matches = response.json()["results"]

selected_property = st.selectbox(
    "Select Property",
    matches,
    format_func=lambda p:
        p["address"]["street"]
)
print(response.status_code)
print(response.json())
