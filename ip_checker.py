import csv
import ipaddress
import json
import os
import urllib.error
import urllib.parse
import urllib.request

from dotenv import load_dotenv
from rich.console import Console
from rich.markup import escape
from rich.table import Table

API_URL = "https://api.abuseipdb.com/api/v2/check"
COLORS = {"TEHLUKELI": "red", "SUBHELI": "yellow", "ASAGI RISK": "green"}


def read_ips(path):
    """Fayldan IP-ləri oxuyur, boş sətirləri və təkrarları atır."""
    with open(path, encoding="utf-8") as f:
        lines = [line.strip() for line in f]
    return list(dict.fromkeys(line for line in lines if line))


def check_ip(ip, api_key):
    """Bir IP-ni AbuseIPDB-də yoxlayır."""
    query = urllib.parse.urlencode({"ipAddress": ip, "maxAgeInDays": 90})
    request = urllib.request.Request(
        f"{API_URL}?{query}",
        headers={"Key": api_key, "Accept": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=10) as response:
        return json.load(response)["data"]


def verdict(score):
    """Bala görə nəticə. Hədləri təlim üçün özümüz seçmişik."""
    if score >= 75:
        return "TEHLUKELI"
    if score >= 25:
        return "SUBHELI"
    return "ASAGI RISK"


def sort_score(row):
    """Balı olmayan sətirləri cədvəlin sonuna göndərir."""
    return -1 if row["score"] == "" else row["score"]


def show_table(results):
    """Nəticələri rəngli cədvəl kimi göstərir, ən yüksək bal yuxarıda."""
    table = Table(title="IP Triage")
    for name in ["IP", "Bal", "Sikayet", "Olke", "Netice"]:
        table.add_column(name)

    for row in sorted(results, key=sort_score, reverse=True):
        table.add_row(
            escape(row["ip"]),
            str(row["score"]),
            str(row["reports"]),
            row["country"] or "",
            escape(row["result"]),
            style=COLORS.get(row["result"], "dim"),
        )

    Console().print(table)


def main():
    load_dotenv()
    api_key = os.environ.get("ABUSEIPDB_API_KEY")
    if not api_key:
        print("Xeta: ABUSEIPDB_API_KEY teyin edilmeyib.")
        return

    results = []
    for text in read_ips("ips.txt"):
        row = {"ip": text, "score": "", "reports": "", "country": "", "result": ""}
        results.append(row)

        try:
            ip = ipaddress.ip_address(text)
        except ValueError:
            row["result"] = "YANLIS FORMAT"
            continue

        if not ip.is_global:
            row["result"] = "DAXILI/XUSUSI IP"
            continue

        try:
            data = check_ip(text, api_key)
        except (urllib.error.URLError, TimeoutError) as error:
            row["result"] = f"XETA: {error}"
            continue

        row["score"] = data["abuseConfidenceScore"]
        row["reports"] = data["totalReports"]
        row["country"] = data["countryCode"]
        row["result"] = verdict(data["abuseConfidenceScore"])

    with open("report.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["ip", "score", "reports", "country", "result"])
        writer.writeheader()
        writer.writerows(results)

    show_table(results)
    print("\nHesabat: report.csv")


if __name__ == "__main__":
    main()
