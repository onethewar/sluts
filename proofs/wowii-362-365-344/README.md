# WOW II 362, 365 and 344

Research direction: BUGZ (pseudonym). AI-assisted mathematical derivation: ChatGPT. Manuscript dated December 3, 2026.

- `proofs.tex`: mathematical manuscript (LaTeX).
- `proofs.txt`: plain-text rendering.
- `verify.py`: finite verification script (Python, NetworkX).
- `results.json`: archived verification results.

The manuscript presents complete proof candidates for #362 and #365, strengthened inequalities, and a deduction of #344 from known mathematics. Independent review, statement equivalence and novelty remain to be established. The reported finite checks do not replace the analytic arguments. No cash prize or formal proof-assistant certification is asserted. The uploaded text was recovered from the research files; byte-for-byte archive identity is not asserted.

To reproduce the reported tests, install NetworkX 3.6.1 and run `python verify.py`. Compile the manuscript with `pdflatex proofs.tex` (twice for references).
