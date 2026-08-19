# Exact-D High-Dimensional Lattice Sphere Packing — Research Brief for Codex

## 0. Goal

We want a **genuine new all-dimensional asymptotic lower bound** for lattice sphere packing.

Let

\[
\Delta_d^{L}
\]

denote the optimal lattice sphere-packing density in dimension \(d\).

The target is to improve the current all-\(d\) lower bound

\[
\Delta_d^{L}\gtrsim c\,d^2\,2^{-d}
\]

to

\[
\boxed{
\Delta_d^{L}\gtrsim c\,d^2\,g(d)\,2^{-d}
\qquad\text{for every sufficiently large }d
}
\]

for **any unbounded function**

\[
g(d)\to\infty.
\]

Even something as weak as

\[
g(d)=\log\log\log\log d
\]

would be interesting if it is rigorous and valid for **every sufficiently large exact dimension \(d\)**.

The recent stronger result

\[
\Delta_d^{L}\gtrsim d^2\log\log d\,2^{-d}
\]

is known only on a special infinite sequence/subsequence of dimensions coming from cyclotomic constructions. Our goal is to remove the dimension restriction.

---

# 1. Starting point: cyclotomic symmetry mechanism

The useful recent construction uses a cyclotomic field

\[
K=\mathbb Q(\zeta_m),
\]

whose degree is

\[
D=[K:\mathbb Q]=\varphi(m).
\]

Take rank \(r\) over \(K\). Then the real/rational dimension is

\[
N=Dr=\varphi(m)r.
\]

Multiplication by \(\zeta_m\) gives a cyclic symmetry of order \(m\).

For a nonzero vector in a faithful cyclotomic component, the orbit under this symmetry has size \(m\). Thus one geometric contact corresponds to an orbit of \(m\) lattice vectors, effectively reducing the number of independent contact constraints by a factor \(m\).

The invariant quadratic-form space has dimension roughly

\[
Q \sim \frac{Dr^2}{2}
      = \frac{Nr}{2}.
\]

The stochastic/deformation argument then produces a gain of order

\[
mQ
\sim mDr^2
= N^2\frac{m}{\varphi(m)}.
\]

If \(m\) is a primorial,

\[
m=\prod_{p\le x}p,
\]

then

\[
\frac{m}{\varphi(m)}
=\prod_{p\mid m}\frac{p}{p-1}
\asymp \log x
\asymp \log\log m.
\]

Hence the stronger bound

\[
\Delta_N^L
\gtrsim
N^2\log\log N\,2^{-N}
\]

along suitable dimensions \(N=\varphi(m)r\).

The main obstruction is therefore purely arithmetic/representation-theoretic:

\[
\boxed{\varphi(m)\mid N.}
\]

For arbitrary exact \(d\), especially prime \(d\), we cannot simply choose a large useful cyclotomic degree dividing \(d\).

---

# 2. What we tried

## 2.1 Naive padding

Take a good dimension

\[
N=d-q
\]

with \(N=\varphi(m)r\), then append \(q\) dimensions.

This fails if the added dimensions are independent/orthogonal.

The density loss from a product/padding construction is roughly controlled by the unit-ball volume ratio. Adding \(q\) independent directions can cost approximately

\[
\left(\frac{d}{q}\right)^{q/2}
\]

or an equivalent exponential-in-\(q\log(d/q)\) factor.

Even when

\[
q=d^{o(1)},
\]

this can be much larger than the desired \(\log\log d\) gain.

Conclusion:

\[
\boxed{\text{ordinary padding is not sufficient.}}
\]

---

## 2.2 Two-level cyclotomic gluing

Consider

\[
m=np,\qquad p\nmid n.
\]

Use two fields

\[
K_m=\mathbb Q(\zeta_m),\qquad K_n=\mathbb Q(\zeta_n).
\]

A natural glued integral order is

\[
R=\mathbb Z[x]/(\Phi_m(x)\Phi_n(x))
\hookrightarrow
\mathcal O_m\oplus\mathcal O_n.
\]

The conductor ratio is the prime \(p\), and the cyclotomic resultant satisfies

\[
\left|\operatorname{Res}(\Phi_m,\Phi_n)\right|
=
p^{\varphi(n)}
\]

in the prime-ratio case.

This gives a nontrivial congruence glue between the components.

Conceptually:

\[
R
\approx
\{(a,b): \rho(a)\equiv b\pmod p\}.
\]

The important phenomenon is:

- vectors with nonzero top \(K_m\) component retain orbit size \(m\);
- vectors whose top component vanishes are forced into a deeper \(p\)-divisible sublattice in the lower component.

So low-orbit support strata may be suppressed arithmetically.

This is the basic mechanism we want.

---

## 2.3 Prime-power tower

Generalize to

\[
m=p^k n,\qquad p\nmid n.
\]

There is the identity

\[
\Phi_n(x^{p^k})
=
\prod_{j=0}^{k}\Phi_{p^j n}(x).
\]

So define

\[
R_{p,k,n}
=
\mathbb Z[x]/\Phi_n(x^{p^k}).
\]

Over \(\mathbb Q\),

\[
R_{p,k,n}\otimes\mathbb Q
\simeq
\bigoplus_{j=0}^{k}\mathbb Q(\zeta_{p^j n}).
\]

The total dimension is

\[
\sum_{j=0}^{k}\varphi(p^j n)
=
p^k\varphi(n).
\]

The symmetry order is

\[
p^k n.
\]

Its symmetry/dimension efficiency is

\[
\frac{p^k n}{p^k\varphi(n)}
=
\frac{n}{\varphi(n)}.
\]

Equivalently, using the top field degree,

\[
\frac{p^k n}{\varphi(p^k n)}
=
\frac{p}{p-1}\frac{n}{\varphi(n)}.
\]

Important consequence:

\[
\boxed{\text{raising }p^k\text{ gives dimension flexibility, but does not itself create the }\log\log d\text{ gain}.}
\]

The \(\log\log\) gain still comes from many **distinct small primes** in \(n\).

The prime-power tower is useful as a hierarchical glue:

- top component missing \(\Rightarrow\) \(p\)-adic restriction;
- top two components missing \(\Rightarrow\) deeper \(p\)-adic restriction;
- etc.

---

# 3. Arbitrary-d decomposition attempts

## 3.1 Additive decomposition, not factorization

We originally considered forcing

\[
d=p^k n.
\]

This is useless for arbitrary \(d\), because \(d\)'s factorization determines the available prime powers and \(n\), and \(n/\varphi(n)\) will not generally be large.

The correct direction is additive:

\[
d=\sum_i d_i
\]

where each \(d_i\) is the dimension of a favorable structured block.

Examples considered:

\[
d_i=p_i^{k_i}\varphi(n_i)r_i.
\]

A base-\(p\) decomposition can represent a quotient as sums of \(p^j\)-scaled blocks, but this still leaves remainder issues and, more importantly, independent direct sums lose the cross-block quadratic degrees of freedom.

---

## 3.2 Consecutive block dimensions \(C,C+1\)

A promising arithmetic trick:

Construct two related glued blocks whose dimensions are

\[
C,\qquad C+1.
\]

Since

\[
\gcd(C,C+1)=1,
\]

every sufficiently large integer \(d\) can be represented exactly as

\[
d=aC+b(C+1).
\]

Indeed, writing

\[
d=qC+r,\qquad 0\le r<C,
\]

one may set

\[
b=r,\qquad a=q-r,
\]

provided \(q\ge r\), which holds if roughly

\[
d\gtrsim C^2.
\]

So if

\[
C\ll d^{1/2},
\]

this solves the **dimension arithmetic exactly**.

One way to make \(C,C+1\) is to use a full cyclotomic conductor chain and optionally append the \(K_1=\mathbb Q\) level.

However, arithmetic exactness is not enough. The resulting lower-conductor/support strata can contribute too many contacts.

---

# 4. Important failure: long conductor chain

Suppose a chain

\[
m=m_0\to m_1\to\cdots\to m_t=1
\]

with

\[
m_{j-1}=p_jm_j.
\]

At one level, the cyclotomic resultant gives suppression approximately

\[
p_j^{\,s},
\]

where

\[
s\sim r\varphi(m_j)
\]

is the dimension of the omitted/lower stratum.

But the geometric cost of deleting \(s\) coordinates from a \(d\)-dimensional shell is approximately

\[
\left(\frac{ed}{s}\right)^{s/2}.
\]

For the glue to dominate, we need roughly

\[
p_j^s
\gtrsim
\left(\frac{ed}{s}\right)^{s/2},
\]

or

\[
\boxed{
p_j^2\gtrsim \frac{ed}{s}.
}
\]

For a simple equal-rank chain this becomes approximately

\[
p_j
\gtrsim
\prod_{i<j}(p_i-1).
\]

Thus the primes must grow very fast.

But then

\[
\sum_j\frac1{p_j}<\infty
\]

and therefore

\[
\prod_j\frac{p_j}{p_j-1}=O(1).
\]

That product is exactly the type of multiplicative gain that should become unbounded.

Hence:

\[
\boxed{
\text{a simple one-dimensional conductor chain cannot simultaneously suppress all strata and retain }g(d)\to\infty.
}
\]

This is an important negative result/heuristic obstruction. Do not return to a simple chain unless a new mechanism changes this balance.

---

# 5. Support-stratum formulation

For a semisimple/glued representation, decompose lattice vectors by which algebraic components are zero/nonzero.

For a support stratum \(S\):

- let \(s_S\) be the orbit size;
- let \(\epsilon_S\) be its relative mean/Siegel intensity after gluing;
- let \(q_S\) be the number/rank of quadratic constraints it imposes.

A useful effective contact intensity is

\[
\eta
=
\sum_S \frac{\epsilon_S}{s_S}.
\]

In the ideal faithful case,

\[
\eta\sim\frac1m.
\]

The stochastic gain should scale heuristically as

\[
\frac{Q}{\eta},
\]

where

\[
Q=\dim(\text{allowed invariant quadratic-form space}).
\]

Thus a sufficient target is

\[
\boxed{
\frac{Q}{\eta}
\gtrsim
d^2g(d)
}
\]

with \(g(d)\to\infty\).

Equivalent bad-stratum requirement:

\[
\boxed{
\sum_{\text{bad }S}
\epsilon_S\frac{M}{s_S}
=O(1)
}
\]

where \(M\) is the full generic orbit size.

If losing \(a\) symmetry levels changes

\[
M\to M/p^a,
\]

then a crude sufficient condition is

\[
\epsilon_a\lesssim p^{-a}
\]

in aggregate.

---

# 6. Why independent block sums are also insufficient

Suppose

\[
d=\sum_i d_ir_i
\]

and use independent inequivalent symmetry blocks.

The invariant quadratic-form dimension is then only

\[
Q
=
\frac12\sum_i d_ir_i^2.
\]

If all copies shared one common faithful field/component, we would prefer something like

\[
Q
\sim
\frac{D}{2}\left(\sum_i r_i\right)^2,
\]

which includes large cross terms.

Therefore independent orthogonal/direct-sum blocks lose exactly the quadratic cross-block degrees of freedom that produce the \(d^2\) gain.

Conclusion:

\[
\boxed{\text{the blocks must be genuinely coupled, or share a common faithful isotypic component.}}
\]

---

# 7. The current best idea: branching/coded glue

The simple chain fails because each low-dimensional support subset is protected by too little glue.

Replace the chain by a **network/graph of algebraic components**.

Think of:

- vertices = cyclotomic/isotypic components;
- vertex weight = real/rational dimension;
- edges = congruence/resultant gluing relations;
- edge capacity = logarithm of the index/suppression supplied by the glue.

For an edge corresponding roughly to

\[
n\leftrightarrow pn,
\]

take capacity of order

\[
c_e
\sim
r_e\,\varphi(n)\log p.
\]

Now consider omitting a subset \(S\) of components with total dimension

\[
s=\dim S.
\]

The geometric shell-volume advantage of such a singular support stratum is roughly

\[
\exp\left(
\frac{s}{2}\log\frac{ed}{s}
\right).
\]

Therefore the glue crossing the cut must supply at least this much logarithmic suppression.

This gives the key cut condition:

\[
\boxed{
\sum_{e\in\partial S} c_e
\ge
\frac{s}{2}\log\frac{ed}{s}
\qquad\text{for every nontrivial support cut }S.
}
\tag{CUT}
\]

If (CUT) holds for every bad support set, the singular-stratum contribution should be controlled.

This is analogous to designing a **weighted expander**.

The hope:

1. choose many useful small-prime symmetries, so

   \[
   \frac{m}{\varphi(m)}
   \]

   is unbounded;

2. couple the components with a branching/expander-like glue graph;

3. every small support subset has many/high-capacity edges leaving it;

4. the arithmetic glue suppression beats the shell-volume entropy;

5. enough components remain in one common faithful isotypic family that

   \[
   Q\asymp \frac{d^2}{D}
   \]

   rather than merely linear in \(d\);

6. obtain an all-\(d\) bound

   \[
   \Delta_d^L
   \gtrsim
   d^2g(d)2^{-d},
   \qquad
   g(d)\to\infty.
   \]

Even

\[
g(d)=\log\log\log d
\]

or slower is acceptable as a first breakthrough.

---

# 8. A computational formulation

This is where Codex should focus.

We need to turn the algebraic design into a finite optimization/search problem.

## 8.1 Variables

Choose a set of cyclotomic conductor nodes

\[
n_1,\ldots,n_t.
\]

For each node \(i\):

- degree

  \[
  D_i=\varphi(n_i);
  \]

- multiplicity/rank

  \[
  r_i\in\mathbb Z_{\ge0};
  \]

- dimension weight

  \[
  w_i=D_ir_i.
  \]

For each admissible gluing edge \(i\leftrightarrow j\), usually where

\[
n_i/n_j=p^a
\]

is a prime power, assign an integer number of glue channels/multiplicity

\[
x_{ij}\ge0.
\]

Approximate edge capacity by

\[
c_{ij}
=
x_{ij}\,
\min(D_i,D_j)\,
\log p.
\]

The exact exponent should eventually be derived from the resultant/index formula.

Total dimension must be exact:

\[
\boxed{
\sum_i w_i=d.
}
\]

No \(d-q\), no asymptotic dimension substitution.

---

## 8.2 Cut constraints

For every support subset \(S\),

\[
s(S)=\sum_{i\in S}w_i,
\]

require

\[
\boxed{
\sum_{i\in S,\;j\notin S}c_{ij}
\ge
\frac{s(S)}{2}\log\frac{ed}{s(S)}
+\text{safety margin}.
}
\]

We probably only need to check

\[
s(S)\le d/2
\]

by symmetry.

This is exponentially many constraints, but we can solve by **cut generation**:

1. optimize with a small initial constraint set;
2. find the most violated cut;
3. add it;
4. repeat.

This is standard survivable-network/expander MILP methodology.

---

## 8.3 Objective

We want to maximize a proxy for the final packing gain.

A crude objective:

\[
G
=
\frac{Q}{\eta}.
\]

Need a computable approximation.

If there is a common faithful conductor \(m\) appearing with total rank \(R\),

\[
Q_{\rm faithful}
\approx
\frac{\varphi(m)R^2}{2}.
\]

Generic orbit size:

\[
M=m.
\]

Then ideal gain proxy:

\[
G_{\rm ideal}
\approx
M Q_{\rm faithful}.
\]

Normalize by \(d^2\):

\[
g_{\rm proxy}(d)
=
\frac{M Q_{\rm faithful}}{d^2}.
\]

We want this to increase with problem size.

For a cyclotomic faithful component,

\[
\frac{M}{\varphi(M)}
\]

is the natural symmetry efficiency.

A target numerical signature would be

\[
g_{\rm proxy}(d)
\sim \log\log\log d
\]

or any other visibly increasing function.

---

# 9. Key algebraic facts to verify rigorously

Codex should not assume the following blindly. It should retrieve/prove exact statements.

## 9.1 Cyclotomic composition identity

For prime \(p\nmid n\),

\[
\Phi_n(x^{p^k})
=
\prod_{j=0}^{k}\Phi_{p^j n}(x).
\]

Verify exact hypotheses.

---

## 9.2 Cyclotomic resultant

For conductors whose ratio is a prime power, the resultant is a power of that prime.

Need the exact formula:

\[
|\operatorname{Res}(\Phi_m,\Phi_n)|.
\]

In particular derive the exact exponent for

\[
m=p^a n,\quad p\nmid n.
\]

This determines glue capacities.

---

## 9.3 Integral order index

For

\[
R=\mathbb Z[x]/\prod_i\Phi_{n_i}(x)
\hookrightarrow
\bigoplus_i\mathcal O_{K_{n_i}},
\]

compute

\[
\left[
\bigoplus_i\mathcal O_{K_{n_i}}:R
\right]
\]

exactly in terms of pairwise resultants/discriminants.

Do this first for 2 components, then 3, then general graph-like selected congruence glues.

---

## 9.4 Orbit size by support

For a vector

\[
v=(v_i)_i
\]

under multiplication by a common root-of-unity generator, determine

\[
|\operatorname{Orb}(v)|
\]

exactly as a function of the nonzero support.

Likely it is an lcm of the conductor orders of the active components.

We need explicit lower bounds for every support set.

---

## 9.5 Mean/Siegel formula for glued semisimple lattice ensembles

We need a rigorous version of:

\[
\mathbb E_\Lambda
\sum_{v\in\Lambda\setminus0}f(v)
=
\text{generic full-dimensional term}
+
\sum_{\text{proper supports }S}
c_S\int_{V_S}f.
\]

The constants \(c_S\) must be bounded/exactly expressed through glue indices.

Do not merely appeal to transitivity unless the homogeneous-space hypotheses are checked.

---

## 9.6 Angular concentration

AGZ use a stochastic deformation on an invariant quadratic-form space.

If the representation decomposes into blocks, compute exactly

\[
\|\Pi_{\mathcal Q}(x\otimes x)\|^2
\]

and its sphere average.

We need

\[
Q/N\to\infty
\]

or whatever precise growth condition the original proof requires.

The mixed construction must preserve the variance/angular estimates up to \(1+o(1)\).

---

# 10. Suggested numerical experiments

## Experiment A: can weighted cut designs exist?

Ignore deep algebra initially.

Create synthetic nodes with:

- weights \(w_i\);
- symmetry factors \(p_i/(p_i-1)\);
- edge capacities allowed only when conductor ratio is a prime power.

Solve:

\[
\sum_iw_i=d
\]

and all cut inequalities (CUT).

Ask whether achievable gain grows with \(d\).

Run for toy dimensions:

\[
d=10^3, 3\cdot10^3, 10^4, 3\cdot10^4, 10^5,\ldots
\]

If optimal normalized gain stays bounded, this direction is likely dead.

If it slowly grows, inspect the graph pattern.

---

## Experiment B: restrict to divisor lattice of a primorial

Let

\[
M=\prod_{p\le P}p.
\]

Nodes correspond to selected divisors of \(M\).

Connect \(n\) to \(np\) when \(p\nmid n\).

This is a subgraph of the Boolean hypercube on prime factors.

That graph is naturally highly connected.

This may be exactly the branching structure we need.

Each vertex has degree up to the number of small primes.

The edge \(n\leftrightarrow np\) has arithmetic capacity proportional to

\[
\varphi(n)\log p.
\]

Search for weighted subsets/multiplicities that make every low-volume support cut expensive.

This is much more promising than a path/chain.

---

## Experiment C: use coding theory for support suppression

Instead of taking the full integral order from the polynomial product, construct congruence conditions using a linear code.

For example, if several identical faithful blocks are available, impose modulo-\(p\) constraints

\[
H(v_1,\ldots,v_R)\equiv0\pmod p
\]

where \(H\) is the parity-check matrix of a good expander/LDPC code.

Then any vector supported on a small subset of blocks violates many parity checks unless it is deeply divisible by \(p\).

This could give exactly the desired property:

\[
\text{small support}
\Rightarrow
\text{large }p\text{-adic divisibility}
\Rightarrow
\text{small Siegel intensity}.
\]

This may be much cleaner than using a complicated conductor graph.

Potential approach:

1. take many copies of the same favorable \(K_m\) block;
2. use a \(p\)-adic expander code to glue them;
3. reserve a small number of extra lower-dimensional modules to make total dimension exactly \(d\);
4. couple those extras into the same code rather than orthogonally padding them.

This deserves high priority.

---

# 11. A possible induction reformulation

A naive induction \(d-1\to d\) with an orthogonal dimension loses about a factor of \(\sqrt d\).

Therefore a one-dimensional extension must provide glue index at least roughly

\[
\boxed{\sqrt d}
\]

to compensate.

This suggests another computational design principle:

For every newly added dimension, couple it by congruence to \(O(\log d)\) existing prime-modulus checks whose combined index is

\[
\prod p_i
\gtrsim \sqrt d.
\]

If each added coordinate can be integrated this way **without destroying the large faithful orbit structure**, an induction over \(d\) might work.

This is only a heuristic direction currently.

---

# 12. Important distinction: what is proved vs speculative

## Reasonably solid / standard

- cyclotomic degree:

  \[
  [\mathbb Q(\zeta_m):\mathbb Q]=\varphi(m);
  \]

- primorial efficiency:

  \[
  m/\varphi(m)\asymp\log\log m;
  \]

- prime-power cyclotomic decomposition identity under suitable hypotheses;

- nontrivial prime-power cyclotomic resultants;

- simple direct-sum padding causes severe density loss;

- dimension divisibility obstructs a globally free faithful cyclic action of the simple AGZ type;

- exact \(d\) cannot be obtained from one useful cyclotomic block for arbitrary \(d\).

## Derived/strong heuristic

- support-stratum entropy approximately

  \[
  \frac{s}{2}\log\frac{ed}{s};
  \]

- cut condition (CUT) should be sufficient to suppress singular support strata;

- weighted expander/coded glue could solve the problem;

- gain proxy

  \[
  M Q/d^2
  \]

  should track the asymptotic improvement.

## NOT YET PROVED

- an all-\(d\) improved bound;

- that a specific branching glue graph satisfies the exact generalized Siegel formula needed;

- that the cut inequality alone is sufficient once all stochastic/angular terms are included;

- that arbitrary remainder dimensions can be coupled with no asymptotically fatal cost;

- that the semisimple/glued invariant quadratic-form space retains exactly the desired cross-block dimension.

Codex must treat all of these as open tasks.

---

# 13. Papers/results discussed

Verify all details against the actual papers before relying on them.

## [Klartag high-dimensional packing lower bound](papers/klartag_2504.05042v2.pdf)

Recent result giving an all-dimensional lower bound of order

\[
c\,d^2\,2^{-d}.
\]

Discussed paper identifier:

- [arXiv:2504.05042 repository copy](papers/klartag_2504.05042v2.pdf)

## [Abuya–Gargava–Zhao cyclotomic symmetry improvement](papers/abuya_gargava_zhao_2606.05105v2.pdf)

Recent result adding roughly a \(\log\log d\) factor along a special sequence of dimensions using cyclotomic symmetry and stochastic ellipsoids.

Discussed paper identifier:

- [arXiv:2606.05105 repository copy](papers/abuya_gargava_zhao_2606.05105v2.pdf)

This is the main proof to understand and modify.

## Earlier algebraic/structured lattice mean-value work

Discussed:

- [arXiv:2107.04844 repository copy](papers/gargava_2107.04844v3.pdf)

Potentially relevant for averaging over algebraic/semisimple lattice spaces.

## Cyclotomic resultant / integral decomposition references

Previously mentioned:

- [arXiv:0708.1423 repository copy](papers/falcone_0708.1423v1.pdf)
- [arXiv:1801.07924 repository copy](papers/hertling_1801.07924v1.pdf)
- [arXiv:2210.06182 repository copy](papers/ueki_yoshizaki_2210.06182v9.pdf)

Do not assume the exact resultant exponents quoted in this brief until checked from a primary source.

---

# 14. Concrete task for Codex

## Main objective

Find a rigorous construction proving

\[
\boxed{
\Delta_d^L
\ge
c\,d^2g(d)\,2^{-d}
\qquad\forall d\ge d_0
}
\]

for some explicit unbounded

\[
g(d)\to\infty.
\]

The rate can be extremely slow.

---

## Phase 1 — reproduce the existing proof symbolically

1. Read Klartag and AGZ.
2. Extract every lemma AGZ uses.
3. Identify exactly where:
   - \(d=\varphi(m)r\);
   - free orbit size \(m\);
   - Siegel averaging;
   - invariant quadratic-form dimension;
   - angular concentration;
   - rank growth;
   enter.
4. Produce a minimal theorem template:

   > If a lattice ensemble in dimension \(d\) has properties A–F, then
   > \[
   > \Delta_d^L\ge c\,2^{-d}F(A,\ldots,F).
   > \]

We need the theorem stated abstractly enough to plug in a new representation.

---

## Phase 2 — prove the exact support-stratum bound

For a glued semisimple order/lattice:

1. classify vectors by support;
2. compute orbit size for each support;
3. compute the exact lattice index/density for each support;
4. derive its contribution to the Siegel transform;
5. compare it with the full-dimensional main term.

The desired generic inequality should look like

\[
\sum_{\text{bad }S}
\exp\left(
\frac{s_S}{2}\log\frac{ed}{s_S}
-
C_S
\right)
\frac{M}{s_{\rm orb}(S)}
=o(1),
\]

where \(C_S\) is the glue capacity crossing the support cut.

This should make the cut condition mathematically precise.

---

## Phase 3 — search for a scalable glue architecture

Try in this order:

### A. Expander-code glue between identical faithful \(K_m\) blocks

Most promising.

Use many rank-1/rank-\(r\) copies of \(K_m\), and impose modulo-prime parity checks from an expander/LDPC code.

Goal:

\[
\text{support size }s
\Rightarrow
\text{at least }h(s)\text{ independent congruence constraints}.
\]

Want

\[
h(s)\log p
\gtrsim
\frac{s}{2}\log\frac{ed}{s}.
\]

### B. Divisor-hypercube glue

Nodes = divisors of a primorial.

Edges = multiply/divide by one prime.

Use the natural high-dimensional cube expansion.

### C. Hybrid

Common faithful \(K_m^R\) top component for the \(d^2\) quadratic-form space, plus a coded lower-level/remainder representation coupled via congruences.

---

## Phase 4 — exact dimension

The construction must satisfy

\[
\boxed{\dim=d}
\]

for every sufficiently large integer \(d\).

No theorem of the form “there exists \(n\in[d-q,d]\)” is enough.

No condition such as

\[
\varphi(m)\mid d
\]

is enough.

Possible methods:

- two coprime structured block dimensions;
- coded remainder coupled to the main module;
- one-coordinate-at-a-time high-index glue;
- mixed representations with dimensions whose gcd is 1.

But any method must be checked against support-stratum entropy.

---

# 15. What would count as success

Any rigorous theorem such as

\[
\Delta_d^L
\ge
c\,d^2\log\log\log d\,2^{-d}
\]

for every sufficiently large \(d\) is a major success.

So is

\[
\Delta_d^L
\ge
c\,d^2(\log\log\log\log d)^{1/10}2^{-d}.
\]

The unbounded factor is the important thing.

Do **not** optimize constants initially.

---

# 16. Recommended first coding job

Write a Python prototype for the abstract weighted-cut model.

Input:

- target \(d\);
- primes \(p_1,\ldots,p_t\);
- candidate node dimensions \(w_i\);
- allowed prime-power gluing edges;
- gain weights.

Output:

1. exact total dimension;
2. minimum normalized cut slack

   \[
   \min_S
   \left[
   \sum_{e\in\partial S}c_e
   -
   \frac{s(S)}2\log\frac{ed}{s(S)}
   \right];
   \]

3. gain proxy;
4. most violated support cut;
5. scalable pattern as \(d\) increases.

Use min-cut separation rather than enumerating all \(2^t\) cuts whenever possible.

Try both:

- MILP;
- heuristic graph search / simulated annealing / local mutation.

The numerical experiment should answer one question quickly:

\[
\boxed{
\text{Can an expanding glue network support an unbounded symmetry gain, or is there another hidden conservation law?}
}
\]

If the answer appears yes, derive the pattern symbolically and prove it.

---

# 17. Short prompt for an autonomous Codex run

You are trying to prove a new all-dimensional asymptotic lower bound for lattice sphere packing.

Current all-\(d\) state: roughly \(c d^2 2^{-d}\). A recent cyclotomic-symmetry construction gives an extra \(\log\log d\) only on special dimensions \(d=\varphi(m)r\).

Goal: prove for every sufficiently large exact integer \(d\)

\[
\Delta_d^L\ge c d^2 g(d)2^{-d}
\]

for any explicit unbounded \(g(d)\to\infty\).

Read the papers listed above and verify every claim. Recast the recent stochastic-ellipsoid proof as an abstract theorem depending on orbit sizes, invariant quadratic-form dimension, Siegel/contact intensity, and angular concentration.

Then investigate replacing the single cyclotomic module by a glued semisimple/coded architecture. The central proposed condition is that every support subset \(S\) of total dimension \(s\) should have glue-cut capacity

\[
\sum_{e\in\partial S} c_e
\ge
\frac{s}{2}\log\frac{ed}{s},
\]

so lower-dimensional singular support strata are suppressed enough to compensate their shell-volume advantage.

A simple conductor chain appears to fail because it forces primes to grow so fast that \(\prod p/(p-1)\) stays bounded. Therefore focus on branching/expander/coding-based glue.

Highest-priority construction: many copies of one favorable faithful cyclotomic module \(K_m\), coupled by modulo-\(p\) expander-code constraints, plus a fully coupled remainder representation so the total dimension is exactly \(d\). Determine whether such coded glue can suppress every low-support vector while retaining the \(m\)-orbit contact saving and a quadratic-size invariant deformation space.

Use computation aggressively:
- derive exact resultant/index formulas;
- formulate the glue design as weighted cut optimization;
- use MILP/min-cut/local search to discover scalable patterns;
- test dimensions growing over several orders of magnitude;
- convert any apparent scaling pattern into a rigorous proof.

Do not claim a result unless every support stratum and exact-\(d\) issue is controlled.
