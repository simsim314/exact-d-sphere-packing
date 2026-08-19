# Proof ledger

Status labels:

- **proved**: a complete proof is present locally or in a checked primary source;
- **conditional**: proved from explicitly listed hypotheses;
- **heuristic**: motivated but not derived;
- **open**: required and presently unavailable;
- **failed**: the proposed route cannot retain an unbounded gain at the stated scale.

## External inputs

| ID | Claim | Status | Source / note |
|---|---|---|---|
| K1 | \(\Delta_d^L\ge c d^2 2^{-d}\) for every \(d\ge2\) | proved | [Klartag, Theorem 1.1](../references/papers/klartag_2504.05042v2.pdf) |
| A1 | AGZ arithmetic ellipsoid theorem gives volume ratio \(\gg mNr\) in dimension \(N=\varphi(m)r\) for their growing-rank regime | proved | [AGZ, Theorem 2.2](../references/papers/abuya_gargava_zhao_2606.05105v2.pdf) |
| A2 | Primorial \(m\) yields \(m/\varphi(m)\asymp\log\log N\) | proved | AGZ proof of Theorem 1.1 plus Mertens/PNT |
| A3 | Every nonzero vector in the faithful \(K^r\) component has orbit exactly \(m\) | proved | AGZ Section 2.1 |
| A4 | \(\dim_{\mathbb R}\mathcal Q_K=Nr/2\) and the projected rank-one norm has the block-mass formula | proved | AGZ Section 2.2, Lemma 2.3 |
| R1 | \(|\operatorname{Res}(\Phi_n,\Phi_m)|=p^{\varphi(m)}\) when \(n/m\) is a positive power of prime \(p\), and is 1 otherwise (for \(n>m>1\)) | proved | [Apostol](../references/papers/apostol_resultants_1970.pdf); [Dresden et al., Theorem 9](../references/papers/dresden_1611.06783v1.pdf) |

## Project claims

| ID | Claim | Status | Dependency / obstruction |
|---|---|---|---|
| P1 | The AGZ stochastic estimates apply in the parameter range \(q\asymp dR\), \(dT=O(\log d/R)\), and \(\log(Mq)=o(\sqrt R)\) used here | proved | Article, orbit-weighted stochastic proposition and explicit error calculation |
| P2 | Descending from the next multiple of \(\varphi(m)\) using Mordell's inequality preserves an unbounded AGZ gain | failed | Each removed dimension costs \(\asymp\sqrt d\); see direction 01 |
| P3 | The weighted cut condition by itself controls all singular support contributions | heuristic | No generalized Siegel formula or exact normalization has been proved |
| P4 | Independent edge capacities add for arbitrary graph glue | open | Congruence constraints may be dependent and their total index changes global covolume |
| P5 | A coded/glued exact-dimensional ensemble retains quadratic-size cross-block deformation space | open | Integral glue does not create real intertwiners between inequivalent rational representations |
| P6 | There exists an explicit unbounded all-dimensional factor \(g(d)\) | proved | \(g(d)=(\log\log d)^{\log(5/4)/(128\log10)}\); article main theorem |
| P7 | The exact support index for a squarefree cyclotomic polynomial order is internal-resultant index times crossing-resultant index | proved | Direction 02; determinant of multiplication by the complementary polynomial |
| P8 | The original asymmetric cut condition remains valid after global covolume normalization | failed | Direction 02; normalization adds a positive share of the total index cost |
| P9 | Every uniform-rank cyclotomic order with controlled support strata has symmetry efficiency at most one | failed | Counterexamples exist at conductor 210 and in the family \(\{1,p,bp\}\); Directions 02--03 |
| P10 | The three-node order on \(\{1,p,bp\}\), \(6b\le p\le8b\), has a strictly feasible support potential with a universal margin | proved | Direction 03, Section 1; all six supports, endpoint bounds, and derivative signs are explicit |
| P11 | The three-node support inequality tensorizes with the same universal unnormalized margin | proved | Direction 03, Section 2; entropy tensorization and exact fiber identities |
| P12 | There are tensor architectures with \(M/C\gg(\log\log C)^\kappa\) for explicit \(\kappa=\log(5/4)/(128\log 10)\) | proved | Direction 03, Section 3; exact product-degree identity, PNT, Mertens, and quantified exponent transfer |
| P13 | \(A^R\oplus\mathbb Z^a\) realizes every \(d=CR+a\) and has the stated component ranks and resultant channels | proved | Direct module decomposition; Direction 03, Section 4 |
| P14 | Independent componentwise Construction-A averages converge to the exact support-covolume mean for the semisimple order | proved | Direction 04; balancedness, Riemann sums, and escape of reduction-kernel vectors |
| P15 | Singular supports contribute \(e^{-\Omega(R)}\) throughout the contact shell when \(C^4\log d\le d\) | proved | Direction 05, Sections 1--3; explicit residue, shell, and \(2^{3^k}\)-support budgets |
| P16 | The AGZ stochastic proof extends to the inverse-closed reducible space \(\mathcal Q\) with exact orbit weights | proved | Direction 05, Sections 4--5; general angular projection lemma and exact orbit-weighted splice |
| P17 | \(\Delta_d^L\gg d^2(\log\log d)^\kappa2^{-d}\) for every sufficiently large exact \(d\) | proved | P10--P16; complete article and internal referee audit are present locally |

## Invariants every candidate must report

For each construction record:

\[
(d,\;\operatorname{covol}\Lambda,\;Q,\;s_{\rm orb}(S),\;
\epsilon_S,\;\beta_S,\;T)
\]

for every rational support stratum \(S\). A construction is not ready for
optimization until all entries have an exact definition and a proved bound.
