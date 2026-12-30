#!/bin/bash
# Curated by Paata Ivanisvili
# numerical values of Section 11 (floating point, not certified)
timeout 900 python3 evaluate.py table 4
for x in 1.05 1.1 1.2 1.3 1.4 1.5 1.6 1.7; do timeout 200 python3 evaluate.py $x 4; done
timeout 100 python3 evaluate.py 1.2
