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
Why thee enteries are suspicious 
1. To many attempts, too fast .Say what happene at 03:25 (16 failures in oe mintue) and that a person typing  a password can't do that.It points to an automated tool.
2. Many usernames from one IP .Say that IP's like 185.220.191.45 tried root ,admin ,test,oracle, ubuntu and uest. A real user knows their own username , so this is usrname guessing.
3. Overlapping attackers at the same time . Say that three different Ip's attacked between 03:20 and 03:29 (98 failures in 10 mintues 0. Several unrelated sources hitting the server together suggests automted scanning .
4. A low-and-slow attacker: Say that 61.177.172.140 made only 20 attempts ,spread from 01:06 to 22:27 .It's quiet on purpose to avoid simple rate-based alerts, but real it still never logged in sucessfully.
5. Normal vs Attack trrafic : Say that legimiate accepted password logins come from the internal address 10.10.5.21 and successeded , while the attackin IP's only produces failure .Also mention that no attacking IP ever got an accepted password , so the attack did not.


## Recommendations
1. Block the top 5 IP's at the fiewall , and use fail2ban to ban any IP after ,say ,5 failed logins in 5 mintues .
2. Disable root login over SSH (permit Rootlogin no in /etc/ssh/sshd/_config), since root was a favorite target.
3.Use SSH keys instead of passwors (passwordAuthentication no) ,so guessing passwords stops working 
4. create a detection rule for 5 or more Failed password  events from one Ip in 5 mintues 
5. Optional : restrict SSH to internal IP;s or a VPN ,since the jump server i internal .
