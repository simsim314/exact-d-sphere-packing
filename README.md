# Exact-dimensional high-dimensional lattice sphere packing

This repository is a working research record for the following target.

For each dimension \(d\), let \(\Delta_d^L\) denote the maximum density of a
lattice sphere packing in \(\mathbb R^d\). Prove, for some explicit unbounded
function \(g(d)\), that

\[
\Delta_d^L \ge c\,d^2 g(d)2^{-d}
\]

for every sufficiently large integer \(d\).

The current rigorous all-dimensional input is Klartag's
\(c d^2 2^{-d}\) bound. Abuya--Gargava--Zhao obtain an additional
\(\log\log d\) factor only along a cyclotomic subsequence. The project aims to
retain an unbounded part of that symmetry gain without any dimension
restriction.

## Repository map

- `article/plain_language_summary.md`: start here for a nontechnical account
  of the result, the connection between Klartag and AGZ, and the exponent.
- `STATUS.md`: current result, proof architecture, and validation status.
- `references/`: versioned primary papers, extracted text, and the original
  research brief.
- `notes/proof_ledger.md`: claim-by-claim status ledger.
- `notes/referee_audit.md` and
  `notes/logical_scaffolding_audit_2026-08-17.md`: internal proof audits and
  the explicit resolution of review objections.
- `notes/directions/`: one file per attempted construction, including failed
  approaches and the reason for failure.
- `notes/summaries/`: stable local summaries of foundational papers.
- `experiments/`: computational searches, configurations, and certificates.
- `src/`: reusable exact-arithmetic and optimization code.
- `article/`: the complete research article, its compiled PDF, and rendered
  pages used for visual verification.

## Research discipline

Numerical evidence is never labeled a theorem. Every claimed bound must state
its quantifiers, dimension set, constants, and dependencies. Failed directions
remain in the repository with a precise obstruction and any reusable lemmas.
