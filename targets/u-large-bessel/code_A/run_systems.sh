#!/bin/bash
# Each line: nu theta n N gap profile
for args in "geometric 0.8 3 3 7 flat" "geometric 0.8 3 3 7 geom" "geometric 0.8 4 3 7 flat" "geometric 0.8 4 3 7 geom" \
            "uniform 0 4 3 7 flat" "cauchy 0 4 3 7 flat" "geometric 0.8 5 3 7 flat" "geometric 0.8 5 3 7 geom" \
            "geometric 0.8 6 2 5 flat" "geometric 0.8 6 2 5 geom" "uniform 0 6 2 5 flat"; do
  timeout 900 python3 exp_system.py $args
done
