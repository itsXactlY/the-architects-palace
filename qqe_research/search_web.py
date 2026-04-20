import urllib.request
import urllib.error
import ssl
import json

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

searches = [
    "QQE indicator Pine Script implementation quantitative qualitative estimation",
    "QQE indicator Python implementation RSI EMA smoothing",
    "QQE enhanced variant tradingview trailing stop",
]

for query in searches:
    print(f"\n=== Searching: {query} ===")
    url = f"https://html.duckduckgo.com/html/?q={urllib.parse.quote(query)}"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        resp = urllib.request.urlopen(req, timeout=15, context=ctx)
        html = resp.read().decode('utf-8', errors='ignore')
        # Extract result snippets
        import re
        results = re.findall(r'class="result__a"[^>]*href="([^"]*)"[^>]*>(.*?)</a>.*?class="result__snippet"[^>]*>(.*?)</span', html, re.DOTALL)
        for i, (url, title, snippet) in enumerate(results[:8]):
            title = re.sub(r'<[^>]+>', '', title).strip()
            snippet = re.sub(r'<[^>]+>', '', snippet).strip()
            print(f"{i+1}. {title}")
            print(f"   URL: {url}")
            print(f"   {snippet[:200]}")
    except Exception as e:
        print(f"Error: {e}")
