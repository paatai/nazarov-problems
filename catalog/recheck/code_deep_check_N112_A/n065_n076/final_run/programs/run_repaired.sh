#!/bin/bash
# Curated by Paata Ivanisvili
# complete run of the final package with the repaired covariance checkers, all twelve dimensions
EX=/cursor/stores/bc-1e1b46d6-99db-5083-8790-16a4527f3ca5/exchange/n112_middle; cd /tmp/final/repaired
echo "start $(TZ=America/Los_Angeles date '+%Y-%m-%d %H:%M:%S PT')"; time bash final_65_76/run_all.sh $EX 8; echo "end $(TZ=America/Los_Angeles date '+%Y-%m-%d %H:%M:%S PT')"
