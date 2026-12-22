#!/bin/sh
# Curated by Paata Ivanisvili
# usage: sh build.sh <directory with mpfr.h and gmp.h> <output file>
g++ -O2 -std=c++17 -I"$1" run_bodies.cpp -o "$2" /usr/lib/x86_64-linux-gnu/libmpfr.so.6 /usr/lib/x86_64-linux-gnu/libgmp.so.10
