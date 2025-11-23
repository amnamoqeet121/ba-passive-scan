"""
ba_passive_scan.py
Simple script that connects to a running OWASP ZAP instance,
requests British Airways through the proxy, lets the passive
scanner work, then pulls alerts and generates an HTML report.

To use:
1. Start ZAP (GUI or daemon) on localhost:8080
2. Make sure ZAP's API is enabled and API key is set.
3. Run:  python ba_passive_scan.py
"""

from time import sleep
from zapv2 import ZAPv2

# ====== CONFIGURATION ======
ZAP_PROXY = 'http://127.0.0.1:8080'
TARGET = 'https://www.britishairways.com'

# Put your ZAP API key here, or leave '' if you disabled the key
API_KEY = 'ieoj6voh3fj5mq52clteea2l4g'

# ===========================

# Connect to ZAP instance
zap = ZAPv2(apikey=API_KEY, proxies={'http': ZAP_PROXY, 'https': ZAP_PROXY})

print(f'[+] Accessing {TARGET} through ZAP (passive scan only)...')
zap.urlopen(TARGET)           # normal GET request, no active attack
sleep(10)                     # wait so passive scanner can analyze responses

print('[+] Fetching alerts for target...')
alerts = zap.core.alerts(baseurl=TARGET)

print(f'[+] Total alerts for {TARGET}: {len(alerts)}\n')
for a in alerts:
    print(f"[{a.get('risk')}] {a.get('alert')} - {a.get('url')}")

print('\n[+] Generating HTML report from ZAP...')
html_report = zap.core.htmlreport()   # built-in HTML report

report_filename = 'ba_passive_report_from_api.html'
with open(report_filename, 'w', encoding='utf-8') as f:
    f.write(html_report)

print(f'[+] Report saved as: {report_filename}')
print('[+] Done. Only passive scanning was used (no active attacks).')
