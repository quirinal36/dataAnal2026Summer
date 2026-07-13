import os

import requests
from dotenv import load_dotenv


url = "https://apis.data.go.kr/1741000/admmSexdAgePpltn/selectAdmmSexdAgePpltn"

load_dotenv()

# params
admmCd = "1100000000"
srchFrYm = "202605"
srchToYm = "202605"
lv = 1
serviceKey = os.getenv("SERVICE_KEY")
if not serviceKey:
    raise ValueError("SERVICE_KEY not found in .env")

params = {
    "serviceKey": serviceKey,
    "admmCd": admmCd,
    "srchFrYm": srchFrYm,
    "srchToYm": srchToYm,
    "lv": lv,
}

try:
    response = requests.get(url, params=params, timeout=30)
except requests.RequestException as exc:
    raise RuntimeError(f"Request failed before receiving a response: {exc.__class__.__name__}") from None

safe_params = params | {"serviceKey": "***"}

print(url)
print(safe_params)
print(response.status_code)
print(response.text)

if not response.ok:
    raise RuntimeError(f"Request failed: {response.status_code} {response.reason}")
