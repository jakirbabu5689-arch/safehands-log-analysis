#!/usr/bin/env bash
grep 'Failed password' auth.log > failed_password.log

awk '{for(i=1;i<=NF;i++) if($i=="from") count[$(i+1)]++}
     END{for(ip in count) print count[ip], ip}' failed_password.log | sort -rn | head -5 > top5_ips.txt

awk 'NR==FNR{top[$2]=1; next}
     {for(i=1;i<=NF;i++) if($i=="from" && ($(i+1) in top)) print $1, $2, $3, $(i+1)}' \
     top5_ips.txt failed_password.log > attack_timestamps.txt

awk '{split($3,t,":"); print t[1]":"sprintf("%02d",int(t[2]/10)*10)}' failed_password.log | sort | uniq -c | sort -rn > failed_per_10min.txt
