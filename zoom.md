# Locating the obstruction at the boundary

Use [the decomposition (S1)–(S2)](split.md). Map to the upper half-plane by a fixed conformal map $f:D\to\mathbb H$. The random harmonic function there has bounded boundary values $U$ on $\mathbb R$ and is their Poisson integral. Here boundary values are taken at prime ends, so we do not require a smooth or locally connected physical wall. One can equivalently use the unit disk with normalized arclength. The assertions below are for each subsequence of the decomposition.

## 1. Boundary values and zoom

There is a jointly measurable choice $U(t)$, bounded by $B$, such that for Lebesgue-almost every fixed $t$ one has, on each compact $K_0\subset\mathbb H$,
$$
    \lim_{\rho\downarrow0}\sup_{w\in K_0}
       \big|H(f^{-1}(t+\rho w))-U(t)\big|=0                     \tag{T1}
$$
almost surely and in all finite moments. Use the bounded harmonic representation theorem and the nontangential limit at Lebesgue points. Vertical limits along a countable sequence give the measurable choice, with value zero on failure. Fubini, a countable exhaustion and bounded convergence prove (T1).

Thus in the order of limits first mesh to zero and then $\rho\downarrow0$, the uncentered fields pulled back by $w\mapsto f^{-1}(t+\rho w)$ converge on fixed compact finite-energy tests to
$$
                       \sigma\Gamma^{\mathbb H}+U(t).              \tag{T2}
$$
The second term is one random constant for the entire half-plane, independent of the GFF. The pullback means testing against the pushed measures. Green energy is preserved by conformal invariance. The same conclusion holds jointly in moments, and uniformly on compact sets of distinct points for the corresponding correlations. This follows directly by (S1)–(S2). For any countable list of fixed tests and compact sets, one can take a diagonal sequence by first choosing the zooms and then meshes sufficiently small at each zoom. These statements concern the field in the indicated coordinates. A pullback does not in general preserve the square lattice.

## 2. A criterion involving only variance

The following properties of this subsequence are equivalent.

1. The centered limit is the zero-Dirichlet GFF of variance parameter $\sigma^2$.
2. Its two-point function at distinct points is $\sigma^2 G$.
3. $H$ is almost surely deterministic.
4. For almost every $t$, and one fixed smooth nonnegative probability density $\lambda$ compactly supported in $\mathbb H$, the variance in the zoom limit of the $\lambda$ integral is $\sigma^2 G_{\mathbb H}(\lambda,\lambda)$.
5. For **one fixed nonempty open patch** $V\Subset D$ the centered covariance of distinct points in $V$ is at most $\sigma^2 G$.

In fact the excess covariance kernel is continuous, positive semidefinite and separately harmonic:
$$
     C(x,y)=\operatorname{Cov}(H(x),H(y)).
$$
It is also nonnegative **pointwise**. Indeed any finite list of values of $H$ is positively associated. Apply height FKG (the common-square calculation of [even §2](even.md)) to the nonnegative harmonic measure tests of [split §4](split.md) at a fixed common radius $r$. Pass to the field limit, then let $r$ increase to one. The Gaussian contributions vanish in $L^2$, and the harmonic contributions are the specified values. Association passes by bounded continuous increasing tests, and the values are bounded. This argument also applies to finite lists of boundary angles with almost sure radial limits. In particular one has a nonnegative boundary covariance off a null set of pairs.

Clearly 3 implies 1, 2 and 5, and 1 implies 2 by integrated testing and continuity off the diagonal. Under 5 continuity gives $\operatorname{Var}H(x)=0$ throughout the patch. Apply this on a countable dense set, then use uniqueness of harmonic continuation on the connected domain to obtain 3. In (T2) the excess variance on any probability test is exactly $\operatorname{Var}U(t)$. Thus 3 implies 4, and 4 implies 3 by Fubini and the Poisson formula.

Another equivalent test is the absence of an excess covariance for **one** pair of distinct points anywhere in $D$. Indeed a nonnegative harmonic function vanishing at an interior point vanishes identically. Apply this argument successively to the two variables of $C$. Thus if the centered result fails on any subsequence, every single distinct interior pair on that subsequence has strictly positive excess over the proposed Green answer.

## 3. A boundary average detecting every failure

In unit disk coordinates write $\bar h_\delta(r)$ for the uniform circle average on the circle of radius $r$ pulled back to $D$. Write $o$ for the physical center. From the same argument,
$$
      \lim_{\delta\downarrow0}\operatorname{Var}\bar h_\delta(r)
         =\frac{\sigma^2}{2\pi}\log(1/r)+\operatorname{Var} H(o).
                                                                    \tag{T3}
$$
In particular for the **whole** sequence, the desired centered convergence is equivalent to
$$
       \lim_{r\uparrow1}\limsup_{\delta\downarrow0}
                           \operatorname{Var}\bar h_\delta(r)=0 .
$$
Each subsequence has a further subsequence as in (S1), and the second term in (T3) is independent of $r$. Its vanishing forces determinism of $H$ everywhere by the pointwise nonnegativity and the harmonic minimum principle. The same equivalence holds with a single fixed nonzero nonnegative interior test whose variance converges to the Dirichlet value. This reduction requires no prescribed convergence of the deterministic means.
