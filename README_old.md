# A candidate all-dimensional improvement for lattice sphere packing

This repository presents an AI-assisted candidate proof that, for every
sufficiently large integer dimension $d$,

$$
\Delta_d^L \ge
c d^2(\log\log d)^\kappa 2^{-d}
$$

with

$$
\kappa=\frac{\log(5/4)}{128\log 10}\approx0.000757109.
$$

where $\Delta_d^L$ is the maximum density of a lattice sphere packing in
$\mathbb R^d$ and $c>0$ is an absolute constant.

If correct, this gives an explicit unbounded improvement over the known
all-dimensional lower bound $c d^2 2^{-d}$. The manuscript combines the
all-dimensional stochastic method with cyclotomic symmetry while using an
exact-dimension construction intended to preserve part of the symmetry gain
for every sufficiently large $d$.

**This is an unverified research draft, not an established theorem.** Its
internal audits and computational checks do not replace independent expert
review.

## Read the result

- [Complete 19-page research article (PDF)](article/Simkin_Lattice_Sphere_Packing_Preprint.pdf)
- [Plain-language explanation](article/plain_language_summary.md)
- [Current proof status and validation record](STATUS.md)

## Repository map

- `article/plain_language_summary.md`: start here for a nontechnical account
  of the result, the connection between
  [Klartag](references/papers/klartag_2504.05042v2.pdf) and
  [AGZ](references/papers/abuya_gargava_zhao_2606.05105v2.pdf), and the
  exponent.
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

## Review status

**Pending independent review by a professional mathematician with relevant
expertise in high-dimensional geometry, lattice sphere packing, probability,
and algebraic number theory.** Until such a review is completed, the main
result should be described and cited only as a candidate theorem in an
AI-assisted research draft.
