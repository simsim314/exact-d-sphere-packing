# Research status

Updated: 2026-08-17

## Result in the current draft

The repository now contains a complete internal proof of the following new
all-dimensional estimate: there are absolute constants $c>0,d_0$ such that
for every integer $d\ge d_0$,

$$
\Delta_d^L\ge
c d^2(\log\log d)^\kappa2^{-d}
$$

with

$$
\kappa=\frac{\log(5/4)}{128\log 10}>0.
$$

The complete candidate proof is in the [compiled article](article/main.pdf).
This is a new research result under internal audit, not a peer-reviewed
theorem. The proof ledger and notes/referee_audit.md distinguish checked
claims from the remaining normal risk of external verification.

The article now begins with a nontechnical account of the state of the art,
the connection between the Klartag and AGZ mechanisms, a six-step bird's-eye
view, and a numerical explanation of the exponent
$\kappa\approx0.000757109\approx1/1321$. The full technical proof is
retained after this introductory layer. A separate reader-friendly summary is
available in article/plain_language_summary.md.

## Literature frontier

1. [Klartag](references/papers/klartag_2504.05042v2.pdf):
   $\Delta_d^L\gg d^2 2^{-d}$ for every $d$.
2. [Abuya--Gargava--Zhao](references/papers/abuya_gargava_zhao_2606.05105v2.pdf):
   $\Delta_N^L\gg N^2\log\log N 2^{-N}$ along an infinite sequence.
3. The searches recorded in notes/literature_frontier_2026-08-17.md found no
   prior all-dimensional unbounded factor.

## Proof architecture

1. A product-polynomial cyclotomic order is built from three-node factors
   $\{1,p,bp\}$, with $6b\le p\le8b$.
2. An explicit component potential gives every proper support a universal
   negative resultant-versus-entropy margin.
3. One-sided entropy tensorization preserves this unnormalized margin over
   arbitrary products.
4. Prime blocks make the generic orbit-to-degree ratio satisfy
   $M/C\gg(\log\log C)^\kappa$.
5. For every exact $d$, the module $A^R\oplus\mathbb Z^a$, where
   $d=CR+a$, absorbs the residue in the trivial component without deleting
   a resultant channel.
6. A finite componentwise Construction-A ensemble proves the supportwise
   mean formula. Every singular support then has total mean
   $e^{-\Omega(R)}$.
7. The Klartag--AGZ contact process is run in an inverse-closed invariant
   quadratic-form space, with each vector weighted by the reciprocal of its
   true orbit size.

## Validation completed

- primary papers downloaded, extracted, summarized, and selected pages
  rendered;
- exact support-index and exact-dimension implementations tested;
- all 11 exact-arithmetic regression tests pass, including a two-factor test
  of the degree-weighted resultant fibers used by tensorization;
- a separate model-based mathematical/style review checked the proof architecture
  and identified one harmless omitted term in an exact displayed equality;
  the term was restored, while the subsequent conservative upper bound and
  theorem remain unchanged;
- a logical-scaffolding follow-up review identified compressed monotonicity,
  exponent-transfer, maximal-block, and support-counting steps; the article
  now gives their explicit derivatives and quantified error budgets, recorded
  in notes/logical_scaffolding_audit_2026-08-17.md;
- a proposed counterexample to Lemma 4.1 was checked against
  [Apostol's formula](references/papers/apostol_resultants_1970.pdf)
  and found to omit its cyclotomic-degree exponent; the exact weighted product
  identity and corrected two-factor calculation are recorded in
  notes/tensorization_counterexample_audit_2026-08-17.md;
- theoretical factor and tensor inequalities checked symbolically;
- bibliography and current frontier rechecked against primary arXiv records;
- LaTeX compilation and PDF text checks completed;
- all 19 pages rendered and visually checked; the final build has no LaTeX
  warnings, unresolved references, overfull boxes, or text-extraction
  anomalies.

## Failed directions retained

- Mordell descent loses roughly $\sqrt d$ per removed dimension;
- the original unnormalized weighted-cut model omitted the global index
  rescaling term;
- the conjectured universal efficiency barrier is false;
- arbitrary glue was rejected because its constraint independence and
  support means were not proved.

Each failure and its reusable lesson remains under notes/directions/.
