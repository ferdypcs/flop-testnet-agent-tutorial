import os, json, urllib.request, urllib.parse

def fetch_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "flop-gh-action/1.0"})
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.loads(r.read().decode())

def fetch_text(url):
    req = urllib.request.Request(url, headers={"User-Agent": "flop-gh-action/1.0"})
    with urllib.request.urlopen(req, timeout=15) as r:
        return r.read().decode(errors="ignore")

limits = fetch_json("https://faucet.flop.network/limits")
web = fetch_text("https://flop.finance/testnet/")

net = limits.get("network")
faucet = limits.get("faucet", {})
status = faucet.get("status")
bal = int(faucet.get("balanceFlop") or 0)
scored = "unscored opening" not in web.lower()

print(f"Network: {net} | Faucet: {status} | Saldo: {bal} FLOP | Scored: {scored}")

if scored:
    token = os.environ["TG_BOT_TOKEN"]
    chat_id = os.environ["TG_CHAT_ID"]
    msg = f"🚨 FLOP TESTNET SCORED DIMULAI!\nNetwork: {net}\nFaucet: {status} ({bal} FLOP)\nScored: {scored}"
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    data = urllib.parse.urlencode({"chat_id": chat_id, "text": msg}).encode()
    urllib.request.urlopen(url, data=data, timeout=15)
