<p align="center">
  <img src="assets/icon.svg" width="120" alt="IP Triage icon">
</p>

# IP Triage

**English** | [Azərbaycanca](README.az.md)

A Python tool that extracts failed SSH logins from logs, checks the IP addresses against AbuseIPDB and shows which ones to investigate first.

<p align="center">
  <img src="assets/terminal-output.png" width="700" alt="Color-coded IP Triage results in the terminal">
</p>

**Sample investigation:** [SSH brute force report](reports/ssh-brute-force.md) (in Azerbaijani), based on the sample log in this repository.

## Features

- Finds `Failed password` lines in SSH logs and counts attempts per IP
- Also accepts a plain list of IPs, one per line
- Checks public IPs against AbuseIPDB (reports from the last 90 days)
- Skips invalid and non-public addresses without using API requests
- Sorts results by risk in a color-coded table and saves them to `report.csv`
- Keeps the API key out of the code

## How it works

```mermaid
flowchart TD
    A["SSH log or ips.txt"] --> B["Extract IPs"]
    B --> C{"Valid public IP?"}
    C -- Yes --> D["AbuseIPDB check"]
    D --> E["Risk level"]
    C -- No --> F["Marked, not sent to API"]
    E --> G["Table and report.csv"]
    F --> G
```

## Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/JamilEldarov/ip-triage.git
   cd ip-triage
   ```

2. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Create a free [AbuseIPDB](https://www.abuseipdb.com) account and generate an API key.
4. Copy the example file:

   ```bash
   cp .env.example .env
   ```

5. Open `.env` and replace `your_api_key_here` with your key.

Never share your `.env` file. It is listed in `.gitignore`, so Git does not track it.

## Usage

Check an SSH log:

```bash
python3 ip_checker.py sample_auth.log
```

Check the IPs in `ips.txt`:

```bash
python3 ip_checker.py
```

## Results

The highest score comes first. If scores are equal, the IP with more failed logins comes first. The tool's output is in Azerbaijani:

| Output | Color | Meaning |
|---|---|---|
| `TEHLUKELI` | Red | High risk, score 75-100 |
| `SUBHELI` | Yellow | Suspicious, score 25-74 |
| `ASAGI RISK` | Green | Low risk, score 0-24 |
| `DAXILI/XUSUSI IP` | Dim | Private or reserved IP, not sent to the API |
| `YANLIS FORMAT` | Dim | Not a valid IP address |
| `XETA: ...` | Dim | The API request failed |

The thresholds were chosen for learning purposes and are not official AbuseIPDB values. A low score does not prove that an IP is safe, so use the results as a starting point for investigation.

## Sample data

**The events in `sample_auth.log` are fictional.**

- `1.1.220.166`, `1.13.79.144` and `1.14.1.5` are real IPs. On December 31, 2026 they were on the blocklist.de list and had an AbuseIPDB score of 100. Scores change over time.
- `203.0.113.45` and `198.51.100.7` are reserved for documentation and are not sent to the API.
