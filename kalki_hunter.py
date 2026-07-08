import socket
import sys
import os
import urllib.request
import requests  # <-- DEKHO YAHAN PAR IMPORT KIYA HAI!

print("=======================================")
print("  KALKI AI - TELEGRAM INTEGRATION v3.0 ")
print("=======================================")

if len(sys.argv) < 2:
    print("[-] Usage: python kalki_hunter.py <website.com>")
    sys.exit()

target = sys.argv[1]
report_file = f"{target}_kalki_report.txt"

print(f"[+] Kalki AI Phase 3 Scanning started for: {target}")

# TELEGRAM ALERT FUNCTION
def send_kalki_alert(message):
    token = "8638186676:AAFXfpBPjfPjmmeEy6yZAhTaNzhvknMO4yw"  # <-- Yahan apna Telegram Bot Token daalein
    chat_id = "6121551287"   # <-- Yahan apni Chat ID daalein
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = {"chat_id": chat_id, "text": message}
    try:
        requests.get(url, params=payload, timeout=5)
    except Exception:
        print("[-] Telegram Alert Bhejne Mein Error Aaya.")

with open(report_file, "w") as f:
    f.write(f"=== KALKI AI SECURITY REPORT FOR {target.upper()} ===\n\n")

    # [1] IP Resolution
    try:
        ip = socket.gethostbyname(target)
        f.write(f"[1] Target IP Address: {ip}\n")
    except Exception:
        print("[-] Error: Could not resolve IP.")
        sys.exit()

    # [2] Port Scanning
    f.write("\n[2] Port Scanning Results:\n")
    ports = [21, 22, 80, 443, 8080]
    open_ports = []
    for port in ports:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1.0)
        result = s.connect_ex((ip, port))
        if result == 0:
            f.write(f"  - Port {port}: OPEN\n")
            open_ports.append(port)
        else:
            f.write(f"  - Port {port}: CLOSED/Filtered\n")
        s.close()

    # [3] WHOIS
    f.write("\n[3] WHOIS Registrar Info:\n")
    whois_data = os.popen(f"whois {target}").read()
    for line in whois_data.split("\n"):
        if "Registrar:" in line or "Abuse" in line or "Creation Date" in line:
            f.write(f"  {line.strip()}\n")

    # [4] Technology & Header Analysis
    f.write("\n[4] Technology & Header Analysis:\n")
    vulnerability_found = False
    vulnerability_details = ""

    if 80 in open_ports or 443 in open_ports:
        url = f"http://{target}"
        try:
            req = urllib.request.Request(url, method="HEAD")
            response = urllib.request.urlopen(req, timeout=3)
            headers = response.info()
            
            server_software = headers.get("Server", "Hidden")
            tech_stack = headers.get("X-Powered-By", "Hidden")
            
            f.write(f"  - Server Software: {server_software}\n")
            f.write(f"  - Backend Tech: {tech_stack}\n")
            
            if server_software != "Hidden":
                vulnerability_found = True
                vulnerability_details = f"Server software version exposed: {server_software}"
                f.write(f"  [!] VULNERABILITY WARNING: {vulnerability_details}\n")
            else:
                f.write("  [+] Server is Secure (Version is Hidden).\n")
                
        except Exception:
            f.write(f"  - Could not fetch HTTP Headers.\n")

# AGAR VULNERABILITY MILI TO TELEGRAM PAR ALERT JAYEGA
if vulnerability_found:
    alert_msg = f"🔥 [KALKI AI ALERT]\nTarget: {target}\nIP: {ip}\nStatus: Vulnerability Detected!\nDetails: {vulnerability_details}"
    print("[+] Sending live alert to your Telegram...")
    send_kalki_alert(alert_msg)

print(f"\n[+] Kalki AI Phase 3 Successful! Report saved in {report_file}")

