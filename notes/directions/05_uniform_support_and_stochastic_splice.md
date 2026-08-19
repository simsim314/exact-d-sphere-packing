# Direction 05: uniform singular-support bound and stochastic splice

Status: **proved, using the publicly posted stochastic-process lemmas of
[Klartag](../../references/papers/klartag_2504.05042v2.pdf) and
[AGZ](../../references/papers/abuya_gargava_zhao_2606.05105v2.pdf), with the
exact orbit-weighted modifications written out in the main article**.

The purpose of this note is to track all estimates uniformly while the tensor
architecture grows with the exact target dimension.

## 1. Parameters

Discard finitely many initial prime blocks so that every factor degree is at
least \(3^{10}\).  For a sufficiently large target dimension \(d\), choose the
largest architecture from Direction 03 whose degree \(C\) satisfies

\[
C^4\log d\le d.
\]

Write

\[
d=CR+a,\qquad 0\le a<C,
\]

and take \(L=A^R\oplus\mathbb Z^a\).  Then

\[
R\ge\frac{d}{2C}\ge\frac12C^3\log d.
\]

If \(k\) is the number of three-node factors, the number of rational
components is \(3^k\).  Since \(C=\prod_jC_j\) and every retained factor has
\(C_j\ge3^{10}\),

\[
C\ge3^{10k},\qquad3^k\le C^{1/10}.
\]

The architecture also satisfies, with absolute constants,

\[
\log M\ll\log C,\qquad k\ll\log C.
\]

## 2. Exact support mean

Let \(y_x\) be the tensor product of the factor scale potentials from
Direction 03.  Thus

\[
\sum_xc_xy_x=0
\]

and every nonempty proper support \(S\) satisfies

\[
\frac{c_S}{2}\log\frac C{c_S}
+\frac{c_S}{C}I-I_{\rm inc}(S)
-\sum_{x\in S}c_xy_x\le-\delta_0.
\]

Only the global trivial node \(0\) has its multiplicity changed from \(R\) to
\(R+a\).  Put

\[
\eta=\frac{ay_0}{d},\qquad \widetilde y_x=y_x-\eta.
\]

Then the exact-dimensional determinant constraint holds:

\[
\sum_x(Rc_x+a\mathbf1_{\{x=0\}})\widetilde y_x=0.
\]

For support \(S\), set

\[
c=c_S,\quad
\varepsilon=\mathbf1_{\{0\in S\}},\quad
s=Rc+a\varepsilon.
\]

After normalizing the full covolume to \(v_d=\operatorname{vol}(B_d)\),
Direction 04 gives the limiting logarithmic mean number of support-\(S\)
vectors in the unit ball:

\[
\begin{aligned}
L(S)={}&\log v_s-\frac{s}{d}\log v_d
+\frac{s}{d}RI-RI_{\rm inc}(S)\\
&-\sum_{x\in S}(Rc_x+a\mathbf1_{\{x=0\}})\widetilde y_x.
\end{aligned}
\]

The uniform unit-ball estimate

\[
\log v_s-\frac{s}{d}\log v_d
\le\frac s2\log\frac ds+K\log d
\]

follows immediately from the standard two-sided Stirling bounds for the
Gamma function.  Comparing \((s/2)\log(d/s)\) with
\(R(c/2)\log(C/c)\) by the mean-value theorem costs at most
\(K(a+1)\log d\).

The index-normalization error is

\[
RI\left|\frac{s}{d}-\frac cC\right|
\le\frac{aI}{C}\le a\log M.
\]

For the scale error,

\[
\left|
\sum_{x\in S}(Rc_x+a\mathbf1_{\{x=0\}})\widetilde y_x
-R\sum_{x\in S}c_xy_x
\right|
\le2a|y_0|.
\]

The factor formulas and \(6b\le p\le8b\) give a uniform bound on the trivial
factor scale, so \(|y_0|\ll k\).  Combining the estimates,

\[
L(S)\le-\delta_0R+KC\log d
\]

uniformly over every nonempty proper \(S\).  Since
\(R\ge C^3\log d/2\), for all sufficiently large \(d\),

\[
\frac{KC\log d}{R}\le\frac{2K}{C^2}\longrightarrow0,
\]

and hence

\[
L(S)\le-\frac34\delta_0R.
\]

## 3. The whole contact shell

Let \(q=\dim\mathcal Q\), with \(\mathcal Q\) as in Direction 03.  Then

\[
q=1+\frac{C-1}{2}R^2\asymp dR.
\]

The stopping time used below satisfies

\[
T\ll\frac{\log(Mq)}q,\qquad
dT\ll\frac{\log d}{R}.
\]

The operator-norm localization in AGZ places every possible new contact in a
ball of radius

\[
\rho_T\le
\left(a_0-K\sqrt{dT}\right)^{-1/2}.
\]

Therefore

\[
\log\rho_T\ll d^{-1}+\sqrt{\frac{\log d}{R}}.
\]

Replacing the unit ball by this outer ball adds at most

\[
s\log\rho_T
\ll C\sqrt{R\log d}=o(R)
\]

to every proper-support logarithmic mean.  Explicitly,
\[
\frac{C\sqrt{R\log d}}R
\le\frac{\sqrt2}{\sqrt C}\longrightarrow0.
\]
Thus, uniformly in the full contact
shell,

\[
\mathbb E\,N_S(\rho_T)\le e^{-\delta_0R/2}.
\]

There are \(3^k\) rational components and at most \(2^{3^k}\) supports.
Every retained factor has degree \(C_j\ge3^{10}\), so
\[
C=\prod_{j=1}^kC_j\ge3^{10k},
\qquad
3^k\le C^{1/10}.
\]
Thus the logarithm of the number of supports is at most
\((\log2)C^{1/10}=o(R)\), since \(R\ge C^3\log d/2\).
Summing over all proper supports gives
\[
\mathbb E\,N_{\rm singular}(\rho_T)
\le e^{-\delta_0R/3}.
\]

Orbit weights are at most one, so the same estimate controls the complete
singular part of the orbit-contact functional and its time integral.

## 4. A general angular lemma

Let \(\mathcal Q\subset\operatorname{Sym}(\mathbb R^d)\) contain the identity,
let \(q=\dim\mathcal Q\), and let \(\Pi\) be Hilbert--Schmidt projection onto
\(\mathcal Q\).  If \(\omega\) is uniform on \(S^{d-1}\), then
\[
\mathbb E\|\Pi(\omega\otimes\omega)\|_{HS}^2
=\frac{2q+d}{d(d+2)}.
\]

Indeed, for every symmetric \(B\),
\[
\mathbb E\,B[\omega]^2
=\frac{2\operatorname{Tr}(B^2)+\operatorname{Tr}(B)^2}{d(d+2)}.
\]
Sum this identity over a Hilbert--Schmidt orthonormal basis of
\(\mathcal Q\), and use
\(\|\Pi(\operatorname{Id})\|_{HS}^2=d\).

The map
\[
\omega\longmapsto\|\Pi(\omega\otimes\omega)\|_{HS}
\]
is 2-Lipschitz.  Normalize its square to have mean one and apply spherical
concentration exactly as in AGZ's angular-block lemma.  If
\[
r_{\rm eff}:=\frac{2q+d}{d}\asymp R,
\]
then, for \(0\le\lambda\le c\sqrt{r_{\rm eff}}\),
\[
\mathbb E\exp\left(
\lambda\frac{d(d+2)}{2q+d}
\|\Pi(\omega\otimes\omega)\|_{HS}^2
\right)
\le C e^\lambda.
\]

This removes the need for a separate unequal-block calculation.

## 5. Orbit-weighted AGZ process

The space
\[
\mathcal Q=
\mathbb R\operatorname{Id}_{R+a}
\oplus\bigoplus_\sigma\operatorname{Herm}(\mathbb C^R)
\]
contains the identity and is closed under inversion on its positive cone.
It is invariant under the cyclic group of order \(M\).  The AGZ
contact-preserving process therefore applies.

For a nonzero lattice vector \(x\), let \(o(x)\) be its true orbit size and
define
\[
K_t(\Lambda)=
\sum_{0\ne x\in\Lambda}\frac1{o(x)}
\mathbf1_{R_t}(x)
\Phi\left(
\frac{a_0-\|x\|^{-2}}{\beta(x)\sqrt t}
\right).
\]
Each orbit imposes one contact equation, so
\[
\dim F_{A_t}\ge q-
\sum_{x\in\partial E_{A_t}\cap\Lambda}\frac1{o(x)}.
\]
The fixed-vector and localization proofs in AGZ are unchanged and give
\[
\mathbb E_{\rm Brownian}N_{\rm orbit}(t)
\le2K_t(\Lambda)+e^{-cd}.
\]

The radial lemma together with Section 4 gives, for the generic full support,
\[
\mathbb E_{\rm lattices}K_t^{\rm generic}
\le\frac{K}{M}e^{\gamma t},
\qquad
\gamma=\frac{d(2q+d)}{8(d+2)}.
\]
The range condition is valid because
\(\log(Mq)=o(\sqrt R)\).  Section 3 makes the singular part
\(e^{-\Omega(R)}\).

Choose
\[
T=\gamma^{-1}\log\left(\frac{M\gamma}{K_0}\right)
\]
with a sufficiently large absolute \(K_0\).  Direction 04 permits the
auxiliary prime ideals to be taken so large that the finite Construction-A
ensemble has
\[
\mathbb E_{\rm lattices}\int_0^TK_t\,dt<\frac1{100}
\]
and expected nonzero-vector count in the radius-\((1-1/d)\) ball less than
\(e^{-1}+o(1)\).  Markov's inequality selects one invariant lattice for which
the initial ball is free and the contact integral is at most \(1/10\).

Repeating AGZ's determinant-drift proof with
\(\dim\mathcal Q=q\) and the exact orbit count gives
\[
\mathbb E\log\det A_T\le-\frac{qT}{2}+O(1).
\]
The error is \(O((\log d)^{3/2}/\sqrt R)=o(1)\).  Hence one realization
produces a lattice-free ellipsoid \(E\) with
\[
\frac{\operatorname{vol}(E)}{v_d}
\gg (M\gamma)^{q/(4\gamma)}.
\]
Since
\[
\frac{q}{4\gamma}
=\frac{2q(d+2)}{d(2q+d)}
=1-O(R^{-1})
\]
and \(\log(M\gamma)=O(\log d)=o(R)\),
\[
\operatorname{vol}(E)\gg Mq\,v_d.
\]
Finally \(Mq\gg d^2(M/C)\), and the translates of \(E/2\) give
\[
\Delta_d^L\gg d^2\frac MC\,2^{-d}
\gg d^2(\log\log d)^\kappa2^{-d}.
\]
