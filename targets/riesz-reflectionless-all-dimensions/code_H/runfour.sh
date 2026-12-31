#!/bin/bash
# Curated by Paata Ivanisvili
for x in "$@"; do (time ./runall.sh f$x.txt log_$x.txt 4 7) > r$x.txt 2>&1; done
