# SafeHands Insurance: Brute-Force Log Analysis (Task 2)

**Analyst:** Ijaz Ullah
**Host:** jump01 (internal Linux jump server)
**Log date:** 18 Nov 2026

## Files
| File | Purpose |
|---|---|
| generate_auth_log.py | Python script that generates the fake 500-line auth.log |
| auth.log | Generated sample log |
| analyze.sh | grep + awk commands used for the analysis |
| top5_ips.txt | Top 5 attacking IPs with failure counts |
| attack_timestamps.txt | Timestamps of every failed attempt from those 5 IPs |
| failed_per_10min.txt | Failures per 10-minute window |

## How to reproduce
    python3 generate_auth_log.py
    bash analyze.sh

## Method
1. Filter failed logins: `grep 'Failed password' auth.log`
2. Count per IP with awk (the IP is the field after the word "from")
3. Sort and take the top 5: `sort -rn | head -5`
4. Group failures into 10-minute windows with awk to find the peak

## Findings
auth.log has 500 lines. 300 are `Failed password` events, 200 are normal activity (cron jobs and 20 legitimate logins).

### Top 5 attacking IPs
| Rank | IP | Failed attempts | Active window |
|---|---|---|---|
| 1 | 185.220.101.45 | 100 | 03:12 - 03:39 |
| 2 | 45.155.205.233 | 80 | 03:20 - 03:44 |
| 3 | 103.145.13.77 | 60 | 03:05 - 03:29 |
| 4 | 194.26.29.102 | 40 | 14:01 - 14:24 |
| 5 | 61.177.172.140 | 20 | 01:06 - 22:27 (low and slow) |

### Peak window
**18 Nov 2026, 03:20 - 03:29: 98 failed logins in 10 minutes** (about a third of all failures). The busiest single minute was 03:25 with 16 failures. Three attackers were active at the same time in this window.

## Why these entries are suspicious
(write this in your own words, see the prompts below)

## Recommendations
(your ideas)
