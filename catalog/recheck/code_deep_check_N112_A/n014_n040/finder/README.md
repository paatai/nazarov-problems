# Curated by Paata Ivanisvili

Search programs. They only FIND the certificates and are not part of the proof; the proof uses checker 1 in ../../n014_n064/checker1 (check_cover.py, verify_cov.py, rig.py, local.py) and the data files.
Needed: numpy, scipy, clarabel, python-flint. The search verifies every certificate at once, so the checker modules must be found: call the programs with PYTHONPATH=../../n014_n064/checker1.

* `find_cov.py`: floating point SDP of one box with the radial functions f, g, D (used for n <= 31 and for the ball boxes of all n)
* `find_e.py`: the same with extra radial functions D_k and steps, all orthonormalised together (n >= 32)
* `geom.py`: floating point geometry: multipliers r_j, lambda_j, Gegenbauer polynomials
* `certify.py`: rounding of an SDP solution to a rational certificate and immediate exact verification
* `cover.py`: drivers: adaptive subdivision of the parameter domain (main: n <= 19, main27: n = 20-31, maine: n >= 32)
* `prod.py`: runs cover.py and check_cover.py for a list of dimensions within a time budget
* `parts.py`: splits the todo list of one dimension into parallel parts and merges the results
* `redo.py`: unites neighbouring open boxes and distributes them again
* `moreparts.py`: distributes the open boxes over more parallel parts
* `repair.py`: after interrupted runs: drops broken lines and lost references and proves the holes again
* `onep.sh`: production of one part of one dimension
* `finish.sh`: merge, repair, final check of one dimension
* `disp4.sh`: starts the dimensions in order
* `startfrom.py`: warm start from the leaves of a dimension which is still running
* `resplit.sh`: clean stop, redistribution over k parts and restart of one dimension
* `refresh.sh`: restarts the running parts with the present program version
