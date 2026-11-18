import random
from datetime import datetime, timedelta

random.seed(1)

day = datetime(2026, 11, 18)

# (ip, attempts, start hour, start minute, duration in minutes)
attackers = [
    ("185.220.101.45", 100,  3, 12,   28),
    ("45.155.205.233",  80,  3, 20,   25),
    ("103.145.13.77",   60,  3,  5,   25),
    ("194.26.29.102",   40, 14,  0,   25),
    ("61.177.172.140",  20,  1,  0, 1320),   # low and slow, all day
]
users = ["root", "admin", "test", "oracle", "ubuntu", "guest"]
lines = []

for ip, count, hh, mm, dur in attackers:
    begin = day.replace(hour=hh, minute=mm)
    for _ in range(count):
        t = begin + timedelta(seconds=random.randint(0, dur * 60))
        stamp = t.strftime("%b %d %H:%M:%S")
        lines.append((t, f"{stamp} jump01 sshd[{random.randint(1000,9999)}]: Failed password for {random.choice(users)} from {ip} port {random.randint(30000,65000)} ssh2"))

# 20 normal logins by staff
for _ in range(20):
    t = day.replace(hour=random.randint(8, 17), minute=random.randint(0, 59), second=random.randint(0, 59))
    stamp = t.strftime("%b %d %H:%M:%S")
    lines.append((t, f"{stamp} jump01 sshd[{random.randint(1000,9999)}]: Accepted password for asma.khan from 10.10.5.21 port {random.randint(30000,65000)} ssh2"))

# 180 CRON noise lines -> total 500
for _ in range(180):
    t = day + timedelta(seconds=random.randint(0, 86399))
    stamp = t.strftime("%b %d %H:%M:%S")
    lines.append((t, f"{stamp} jump01 CRON[{random.randint(1000,9999)}]: pam_unix(cron:session): session opened for user root"))

lines.sort()
with open("auth.log", "w") as f:
    for t, line in lines:
        f.write(line + "\n")
print("Wrote", len(lines), "lines")
