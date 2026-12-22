Curated by Paata Ivanisvili

Search scripts (floating point linear and semidefinite programming, exact rounding). They are NOT part of the proof; the proof uses only
../verify_alldim.py and ../verify_fd.py together with the data files. The scripts are kept as they were used; they read and write their files in the working directory.

full.py         linear algebra: all L with vertex sum 0 (classes K=0,1,2,...);   polys.py, ext.py   exact evaluation of the multipliers
lpfull.py, cert13.py, roundseq.py          order 13 (and 7, 9, 11), all dimensions: linear programme on a grid and rounding
sostail.py, roundsos.py                    sum-of-squares certificate for order 13, x >= 2, with exact correction of the rounding errors
assemble_all.py, export_alldim.py          write forms_alldim.json
coefpos.py, polya.py, findcert.py          fixed dimension: linear programme with sign conditions on the coefficients of (X+e+c)^k P, rounding, exact test
export_fd.py                               writes certificates_fd.json
