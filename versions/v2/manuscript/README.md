# The Lagarias–Sun size and perimeter conjectures for reciprocal supernorms

Build `note.tex` with Tectonic 0.17.0 (`tectonic note.tex`) or run `pdflatex note.tex` twice. The bibliography is included in the main file.

The linked Lean declaration `SupernormSizeAsymptotic.result` proves the unrestricted size limit in Theorem 1. The perimeter limit, the reciprocal-norm product limit, and Corollaries 2–4 have written proofs. The pointwise ordering fails by the exact calculation at perimeter 5.

Run `python3 verify.py` for the finite rational checks. It compares the unrestricted size recurrence, the unrestricted perimeter identity, and the reciprocal-norm perimeter identity with direct sums for 1 ≤ n ≤ 16. It also checks the capped size and perimeter identities for M = 1, 2, 3 and the power-weighted supernorm identities for β = 2, 3 up to n = 10, and the capped largest-part identities for M = 1, 2, 3 up to n = 5.

License: CC BY 4.0.
