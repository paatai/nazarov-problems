#!/bin/bash
# Curated by Paata Ivanisvili : tables of version 1 (floating point search; not needed for the proof); the results are in tables.tar.gz
cd "$(dirname "$0")"
for lam in .6667 .5385 .4286 .7727 .8571 .4815 .5833 .7083 .6250 .8182 .9048 .5000 .4000 .7400 .5600 .3333 .9500; do l=$(python3 -c "
d={'.6667':.8/1.2,'.5385':.7/1.3,'.4286':.6/1.4,'.7727':.85/1.1,'.8571':.9/1.05,'.4815':.65/1.35,'.5833':.7/1.2,'.7083':.85/1.2,'.6250':.75/1.2,'.8182':.9/1.1,'.9048':.95/1.05,'.5000':.5,'.4000':.4,'.7400':.74,'.5600':.56,'.3333':1/3.,'.9500':.95}
print('%.12f'%(d['$lam']-1e-9))"); OMP_NUM_THREADS=1 nice -n 10 ./verify_out $l 1e-5 1.03 .004 1.03 .998 .7 > tab_$lam.txt 2> tlog_$lam.txt; tail -n 1 tlog_$lam.txt; done
echo ALLDONE
