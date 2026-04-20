import urllib.request
import ssl
import re

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

urls = [
    ("pandas_ta_qqe", "https://raw.githubusercontent.com/twopirllc/pandas-ta/main/pandas_ta/momentum/qqe.py"),
    ("cybotrade_qqe_mod", "https://docs.cybotrade.rs/indicators/indicators/qqe_mod"),
]

for name, url in urls:
    print(f"\n{'='*60}")
    print(f"Fetching: {name}")
    print(f"{'='*60}")
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        resp = urllib.request.urlopen(req, timeout=20, context=ctx)
        data = resp.read().decode('utf-8', errors='ignore')
        with open(f"{name}.txt", 'w') as f:
            f.write(data)
        print(data[:3000])
    except Exception as e:
        print(f"Error: {e}")
