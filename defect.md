# Arbitrary changes on separated parts of a diagonal wall

Keep the setup of [the diagonal rectangle](diagonal.md), including two possibly different reference profiles. Choose an integer $K\ge1$. On either end independently, choose any collection of intervals $[l,r]$ with even endpoints and length at most $K$. Replace the profile on each interval by **any** admissible even heights with the two endpoint values unchanged. Require distance at least $g$ between intervals on the same end. No location restriction relative to the corners is needed.

For $g$ larger than a fixed constant depending on $K$ and the reference profiles, the **centered** convergence to the Dirichlet GFF holds, with the normalization and modes of convergence of [the decomposition](split.md). This permits a positive density of changes. If $g\to\infty$ the **uncentered** convergence also holds with zero trace. With a fixed sufficiently large $g$, zero trace still follows if the total number of changed intervals is $o(W)$. For instance on an otherwise flat end one may independently insert heights $2$ or $-2$ at separated even sites in any deterministic pattern, including ones changing with the mesh.

We first prove uniform estimates for the end planes. The [current argument](currents.md) gives the conclusions from those estimates. All matrix names are as in [the transfer](diagonal.md), for either comparison sign $e$. We treat one end at a time.

## 1. A local ratio

Let $E$ be the observation matrix of the reference profile and write
$$
      B_0=V_0^tD^{-1}E,\qquad H=B_0^{-1}V_0^tD^{-1},
$$
where $V_0$ contains the first $n=W/2$ columns of $V$ and $V_1$ the rest. The norm of $B_0^{-1}$ is uniformly bounded. Indeed the full plane has bounded graph by [(D2)](period.md), and $D^{-1}E$ has singular values bounded above and away from zero since the columns of $E$ are orthogonal with lengths between one and $\sqrt2$.

Write $E'$ for the observation matrix after just one interval change. The two matrices differ only in the sites $l+1,\ldots,r$ and the corresponding columns, because the total particle count on those sites is unchanged. We claim
$$
               |\det(V_0^tD^{-1}E')|\ \ge\ c_K |\det B_0|              \tag{D6}
$$
uniformly for sufficiently large widths. Constants may also depend on the reference profiles.

First compare the modified partition sums at finite height, changing the bottom end only and using a fixed flat profile at the top. Take $M$ even and sufficiently large to bound all the wall data in absolute value with at least four units to spare. In either modified model, for any fixed set of $s$ sites, the probability of heights at least $-M$ simultaneously on those sites is at least $2^{-s}$. Indeed compare with the true law with all four walls at $-M$. In that law each marginal has this lower bound $1/2$ by reflection in height, and use positive association. The comparison holds even with the modified weights. Condition in each system on the first and last interior sites of every odd-time level. There the height in the comparison is at most $-M+1$, while in the modified law it is at least $-1$. The extra factors are now constant, and the remaining laws are ordered by the usual boundary comparison. Likewise the probability of simultaneous heights at most $M$ is at least $2^{-s}$.

For an upward change with new values $v'_j$ on the changed arc $J$, raise the old field to its maximum with
$$
                      \max_{j\in J}\{v'_j-d(j,\cdot)\}
$$
where $d$ is graph distance on the diagonal domain. This is admissible by parity and the distance criterion. On the event of heights at least $-M$ on the layer at distance $2M+2$ from $J$ the map changes nothing there or farther away, by the Lipschitz bound along a shortest path to $J$. The layer and its inside contain a bounded number of sites, even at a corner. The changed weights have bounded ratio in both directions, including at the sides, and the multiplicity is bounded since all heights near the arc are bounded. This proves a uniform lower bound on the new sum divided by the old sum. Use the reversed construction for a downward change. A general change factors into two such changes via the pointwise maximum. All of these end data are admissible for sufficiently large heights and widths, by the same criterion as for the original profiles.

Finally let the number of transfers tend to infinity at fixed width. By (D1) the full one-particle matrix is $D^{-1}\mathcal L^{2m-1}D^{-1}$. In its $n$th exterior power the largest exponential corresponds uniquely to the first $n$ modes. Its coefficient in the reference partition sum is nonzero since the top flat end also has an invertible leading matrix. The partition comparison therefore gives (D6).

## 2. A sparse compression bound

We use the antiperiodic extension of [period §1](period.md). Divide the $2W$ extended sites into $N=2W/p$ cells of $p$ sites, with $p/2$ observation columns per cell. The finite interval operators are restrictions to the reflection sector of sign $e$, identified isometrically by dividing a reflected extension by $\sqrt2$. For the observation coordinates use the reflection of their labels, with the same sign. The column order within a full pair reverses under reflection.

On the extended chain $H$ is a cell Fourier multiplier at
$$
              \alpha=(2j+1)\pi/N\pmod{2\pi}.
$$
Indeed $Hg$ gives the unique observation coefficients such that $D^{-1}(EHg-g)$ has zero leading projection. At each multiplier the inverse in this equation is the adjoint inverse of the leading evaluation matrix in [period §1](period.md), with normalized plane waves. Its symbol is uniformly bounded and piecewise continuously differentiable with bounded one-sided derivatives, independent of $N$. To check this, choose the leading list in the open frequency intervals of that proof. Its entries are analytic up to the endpoints and its determinant there is nonzero by the variation test. Use complex conjugation on the opposite interval. We allow a fixed finite set of jumps. The projected residual $I-EH$ is also a bounded cell multiplier. The leading and trailing projections and the operators $D^{\pm1}$ have bounded cell multipliers as well.

Fix a large integer $L$ with $N>4L$. Suppose a subset of cells consists of groups of at most $C_K$ cells, with cyclic distance at least $L$ between **different** groups. If $f$ is supported on those cells, its unitary cell transform satisfies, for every interval $I$ of angular length $1/L$,
$$
        \sum_{\alpha\in I}\|\widehat f(\alpha)\|^2
                         \le C'_K L^{-1}\|f\|^2 .                   \tag{D7}
$$
For one cell per group use the Fejér kernel
$$
       F_L(u)=L^{-1}\left|\sum_{j=0}^{L-1}e^{iju}\right|^2
$$
centered at the midpoint of $I$. Multiplying the squared transform by this kernel and summing gives exactly $\|f\|^2$, by orthogonality and the absence of nonzero cell differences of cyclic distance less than $L$. The kernel is bounded below by $cL$ on $I$. Split into at most $C_K$ such sets and apply Cauchy–Schwarz. By duality the same square bound applies to the restriction of any vector with frequency support in $I$ to those cells. A fixed number of intervals costs only a constant.

Compress $H$ to these cells on both sides, using the site and observation coordinates respectively. The off-diagonal part **between groups** has norm at most
$$
                            C_K\frac{\log(2L)}{L}.                  \tag{D8}
$$
To prove it, convolve the symbol on the continuous circle with $F_L$ using normalized angular measure. This trigonometric polynomial of degree less than $L$ acts only within groups after compression. At angular distance $d$ from the nearest jump, the error is bounded by
$$
          C\left(\frac{\log(2L)}L+\frac1{1+Ld}\right).
$$
Indeed use $F_L(u)\le C\min(L,1/(Lu^2))$ for $|u|\le\pi$, integrating against the Lipschitz error up to distance $d$ and the uniform bound thereafter. Test the compressed error between unit vectors. For the second part use (D7) and Cauchy–Schwarz in bins of width $1/L$ around each jump, summing $C_K/[L(1+j)]$ for $0\le j\le 2\pi L$. This bounds the entire compressed error. Removing its group diagonal at most doubles the norm, giving (D8).

## 3. Perturbing all the intervals

Choose $L$ sufficiently large, and require $g\ge (L+3)p$. Group the extended cells meeting an interval together with those meeting its reflected copy. Different groups have cyclic distance at least $L$, including at either end of the chain. Their sizes are bounded in terms of $K,p$. The grouping is invariant under reflection, so the compression estimates also hold on the physical chain.

Now let $E'$ include all changes. Use coordinate inclusions $U$ on the sites of the changed intervals and $J$ on their old observation columns. Write
$$
 E'=E+UFJ^t,\qquad R=I+J^tHUF .
$$
Here $F$ is block diagonal with bounded block sizes and bounded norm. The diagonal block of $R$ belonging to one interval has absolute determinant bounded below by (D6), by the matrix determinant lemma. Its inverse is uniformly bounded by the singular value product. The off-block norm is bounded by (D8) times $\|F\|$. Thus taking $L$ large gives a uniformly bounded inverse of $R$, independently of the number and placement of the changes. Empty column sets cause no problem.

Write $Z'$ for the graph of $V^tD^{-1}E'$ over the leading coordinates. It exists since $V_0^tD^{-1}E'=B_0(I+HUFJ^t)$ is invertible. Direct multiplication gives
$$
           Z'-Z=V_1^tD^{-1}(I-EH)UF R^{-1} J^t B_0^{-1}.           \tag{D9}
$$
In particular $\|Z'\|\le C_K$. Index the leading modes by $j-n\le0$ and the trailing modes by $j-n>0$, padding by zeros to fixed half-lines. Every weak operator subsequential limit $Z_*$ of the perturbed graphs satisfies
$$
              \|Z_*-Z_{\rm ref}\|\le C_K/L,\qquad
              (Z_{\rm ref})_{a,1-b}=-e{\bf1}_{a=b}.               \tag{D10}
$$
Indeed, test (D9) with any two fixed finitely supported vectors. Their spectral offsets from the middle are bounded. On extension the physical waves thus have cell frequencies within $O(1/W)$ of zero, since $4\mid p$. The same holds after applying the bounded cell multipliers on either side of (D9), using $B_0^{-1}=HDV_0$. Thus $U^t$ and $J^t$ each give a factor $C_K/\sqrt L$ by duality in (D7), once $W$ is large depending on the test. The rest has bounded norm. By (D2) the unperturbed graph converges weakly to the stated reflection. This proves (D10) with a constant independent of the finite tests. If the number of changes is $o(W)$, both restrictions tend to zero on every such test by the $O(W^{-1/2})$ site bound on each transformed wave. In particular $Z_*=Z_{\rm ref}$ then.
