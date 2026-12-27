# Arbitrary bounded ends with few changes

Use [the diagonal transfer](diagonal.md) for either comparison sign. The even heights $v_j$ at pair boundaries of one end may be any uniformly bounded admissible deterministic data with zero lateral heights. Pass to a subsequence as in [the entrance law](entrance.md) and assume
$$
 \frac1n\sum_{j=1}^n v_j\delta_{j/n}\longrightarrow v(x)\,dx,
 \qquad
 \frac1n\sum_{j=1}^n{\bf1}_{v_j\ne v_{j-1}}\delta_{j/n}
                   \longrightarrow \rho_c(x)\,dx .
$$
These limits exist after further extraction. We prove that the entrance profile satisfies
$$
          U(x)=v(x)\quad\text{a.e. on }\{\rho_c=0\},
                                     \quad\text{almost surely}.    \tag{Flat1}
$$
This includes mixtures of different levels on mesoscopic intervals, with arbitrarily many changes as long as their number is sublinear. The profile on the opposite end can be arbitrary bounded admissible data. The two comparison signs give the same trace on the indicated set.

## 1. Several macroscopic steps

Let $G(P)$ be the positive amplitude in [subexp §1](subexp.md), and $Q$ the physical projection of [plateaux §2](plateaux.md). We will compare with profiles of a particular simple kind. On a flat background make $s$ steps of size two in one direction, then $s$ steps back. Here $s$ is fixed. Suppose the $2s$ jump positions lie in an interval of length $O(L)$, are mutually separated by at least $cL$ and at least $cL$ from both ends of the strip, with $L\to\infty$ and a fixed $c>0$. Distances here count pairs. Then the amplitude relative to flat is bounded above and below by constant multiples of $L^{-s}$. Moreover the physical projection at entries both at distance at least $cL$ from the jumps differs from the flat projection by $O(1/L)$.

Indeed write $a_i$ for the positions of full pairs and $b_j$ for those of empty pairs, using $1\le i,j\le s$. Replace the flat sum columns at $b_j$ by the difference columns at $a_i$ in any matching. The absolute determinant of this basis change relative to the standard new columns is $2^s$. In the notation of [plateaux §1](plateaux.md), the reduced matrix $R_{ji}=(H b_{a_i})_{b_j}$ (the inner $b$ denotes a difference column) is up to row and column signs
$$
                  h_{b_j-a_i}\ \pm\ h_{b_j+a_i-1}.
$$
The signs factored out here are consistent across the matrix by the sine and cosine products of [pulse §1](pulse.md) and [six §1](six.md). Write $\theta_p=(p-1/2)\pi/(2n)$. Using the leading terms of $h$ in [plateaux §1](plateaux.md), the entries become
$$
  \frac{w_*}{2n}
  \left(\frac1{\sin(\theta_{b_j}-\theta_{a_i})}
          \ \pm\ \frac1{\sin(\theta_{b_j}+\theta_{a_i})}\right)
              +O(L^{-3}).
$$
For the error use odd symmetry and reflection at $n$. After multiplying by $L$ every limiting matrix of the displayed leading terms is invertible. If $n/L$ stays bounded, extract limiting angles. They are distinct in $(0,\pi/2)$ and the sum or difference combines into a Cauchy kernel on their squared sines with nonzero separate factors. For example the sum has numerator $2\sin\theta_{b_j}\cos\theta_{a_i}$. If $n/L\to\infty$ and the distance of the group from both ends divided by $L$ tends to infinity, only the Cauchy kernel on the rescaled differences survives. If instead the group is within $O(L)$ of an end, rescale positions relative to it by $L$. The two terms become, up to constants and signs, $1/(u-v)\pm1/(u+v)$ with distinct positive coordinates. Again this is a Cauchy kernel with separate nonzero factors, now in squared positions. These alternatives exhaust subsequences. Cauchy invertibility follows by clearing the simple poles in a linear combination of columns and counting zeros.

Thus $|\det R|\asymp L^{-s}$ and $\|R^{-1}\|=O(L)$. This proves the amplitude assertion. The projection correction is the multi-column form of the inverse update in [plateaux §2](plateaux.md), with columns $(I-Q^0)b_{a_i}$, middle factor $R^{-1}$ and rows $e_{b_j}^t H$. Both exterior factors at the indicated entries are $O(1/L)$ by the same coefficient estimate and the identity action on sum columns. This proves the projection assertion.

## 2. Changing an interval

For any $\epsilon>0$, any interval $I$ of $d$ consecutive interior even sites, and any admissible change by $+2$ on $I$,
$$
                     G(P+2{\bf1}_I)/G(P)\le C_\epsilon e^{\epsilon d}.
                                                               \tag{Flat2}
$$
All constants may depend on the uniform height bound. The same holds for lowering by reflection. We use two elementary comparison facts.

* A change on $k$ sites with the same lateral heights costs at most $\exp(Ck)$ in either direction for uniformly bounded admissible data. Indeed the repair argument for (D6) in [defect §1](defect.md) uses at most $Ck$ sites within a fixed distance of the changes, in both the good layer event and the multiplicity and weight estimates. Use the pointwise maximum to factor an unordered comparison. The lower probability bound on the layer uses a global constant below all heights by a fixed margin. Let the opposite end tend to infinity at each fixed width.
* Log-supermodularity gives the two plateau comparisons of [plateaux §2](plateaux.md), also when more levels are present, provided each comparison is admissible. Use actual finite rectangles as there, with the opposite end flat. The two sides can be moved together to a different constant in an exterior comparison. The side weights are exponentials of linear functions of heights and thus preserve the lattice condition. After a global shift back to zero sides, the infinite-length ratios are the respective ratios of $G$.

Here are details ensuring admissibility. Fix even $A$ exceeding all absolute heights by at least six. We may assume $d$ sufficiently large. Shorten $I$ by $10A$ sites at each end. In the denominator arrange height $A-2$ at the two new endpoints and $A$ immediately outside them. Interpolate back to the original data in both directions within $3A$ sites at each end, staying in $[-A,A]$ with steps of size at most two. This is possible even if the old interval met a corner. In the numerator use exactly this new denominator with the shortened interval raised by two. Both profiles have changed on only $O_A(1)$ sites.

Increase the entire exterior to $A$ in the ratio. This can only increase the ratio. Subtract two globally in the numerator alone. The common interior heights now have exterior $A-2$ in the numerator and $A$ in the denominator. The ratio increases if the interior values are decreased pointwise to their lowest admissible values above or equal to $-A$ with these exteriors, by the same cross product inequality. These values descend from $A-2$ by two per step to $-A$, stay there and ascend symmetrically. After translating each profile to zero exterior the denominator is a negative plateau with $A$ downward and $A$ upward steps. The numerator has $A-1$ of each.

The numerator relative to flat is bounded above by a constant since its reduced matrix has fixed size and bounded entries. For the denominator move its jumps to distinct positions in the first and last $\delta d$ sites of the shortened interval, with mutual and edge separations at least $c_{A,\delta}d$. This changes only $O(\delta d+ A)$ heights. For fixed small $\delta>0$ the moved denominator relative to flat is at least $c'_{A,\delta}d^{-A}$ by §1. The repair estimate costs $\exp(C_A\delta d+O_A(1))$. Choosing $\delta$ small and absorbing the fixed polynomial proves (Flat2).

The estimate (Flat2) applies in exactly the same way when the common pair of lateral constants for the ratio has bounded **unequal** heights, for example zero on the left and $\pm2$ on the right. Use a common compatible bounded distant end in that sector before the first exterior comparison. The transfer uses the corresponding particle count, as in [weights §3](weights.md), so its leading factors cancel within that ratio. The comparison with the high exterior takes place in finite rectangles, allowing the two exterior choices to have different counts. Only after comparison take the long-rectangle limit. The bounding pair has equal lateral heights as before. In particular for the amplitudes in (Ferm25), on their respective nonzero supports, $p_i/p_j$ and $q_i/q_j$ are at most $C_\epsilon e^{\epsilon|i-j|}$, since moving the position of a deletion or addition shifts just one interval by two. This conclusion about the amplitude ratios uses only admissibility and a common height bound.

## 3. Local replacements

Two consequences for the physical projection are
$$
 \begin{split}
   |Q_{ab}|&\le C_\epsilon e^{\epsilon |a-b|},\\
   Q_{ab}-(Q^0)_{ab}&=o(1)\quad\text{for bounded }|a-b|
             \text{ inside an expanding constant window}.        \tag{Flat3}
 \end{split}
$$
In the second line the distance from both sites to the ends of the window and both corners tends to infinity. The first line follows from (Flat2) by the single-column determinant calculation of [plateaux §2](plateaux.md).

For the second, the local height can be any constant $h$. Compare the exterior with levels $\pm A$ including the sides, distant end and corners. To make both comparisons admissible, inside the flat window leave a central interval of radius $L$ at height $h$ and interpolate from $h$ to the corresponding extreme in the two bands at distances between $L$ and $2L$. Use distinct jumps at macroscopic separations as in §1. Take $L$ tending to infinity sufficiently slowly. These data bracket the original everywhere. For different pairs the local replacement is an unrestricted interval change by two, and its amplitude ratio is bracketed by the two comparison ratios, with the direction given by the sign of the change. For the same pair it is a conditional probability and the same bracketing follows from ordinary boundary comparison. The signs in the determinant ratios depend only on the local column order. After translation each comparison is a stepped plateau as in §1, proving the second line of (Flat3).

This local assertion remains valid with boundedly many prescribed odd zigzag sites **outside** the growing window at a distance tending to infinity from the tested sites, provided the pins are admissible and bounded. Choose the window inside the distances to all of them. At a pin the upper and lower comparison have unrestricted intermediate heights, but every allowed value there lies on the required side of the pin, by choosing $A$ with a margin. Thus meet and join still preserve the required restrictions in the finite-rectangle comparison. The same applies if other distant even data have changed subject to the given bound. This proves the local assertion also for the resulting restricted column matrices with a count-one sum replaced at a pin by the specified coordinate.

## 4. Testing first and second moments

Write $E=E_P$ and $H_P=(V_0^tD^{-1}E)^{-1}V_0^tD^{-1}$. On an exterior vector of physical columns use the linear functional given by taking their determinant against the leading rows $V_0^tD^{-1}$ and dividing by the original leading determinant. Denote evaluation of an operator acting on the original exterior vector followed by this functional by $\langle\cdot\rangle_P$. It has value one on the identity. It need not be a probability expectation on general operators.

For a real sine polynomial $f(x)=\sum_k f_k\sin(k\pi x)$ put
$$
 M_f=\sum_k\frac{2f_k}{k\pi}D C_k D^{-1}.
$$
For $l=1,2$,
$$
      \lim_W\langle d\Gamma(M_f)^l\rangle_P
           = E\left(\int_0^1 U(x)f(x)\,dx\right)^l,             \tag{Flat4}
$$
where the right side is the expectation of the power. Indeed conjugation by $DV$ gives the banded spectral test of [bosons §3](bosons.md). Its fixed powers applied on the vacuum side use only finitely many levels of energy with convergent signed coefficients. The limiting vacuum matrix elements are thus the corresponding Hermite polynomial pairings. Equivalently, insert the damping $e^{-2\pi hE(A,B)}$ of (Ferm9) in these finitely many limiting terms and then let $h\downarrow0$. At positive $h$ the pairings are exactly the moments of $\sum f_k Y_k(h)$ under the one-ended law in [entrance §1](entrance.md). The Gaussian transition from bounded profiles gives convergence of these moments at zero.

Replace $C_k$ in the sum by the pair-midpoint version and omit both $D$ factors to obtain a diagonal matrix $N$. Put $R=M_f-N$. The columns of $E$ are eigenvectors of $N$, so $d\Gamma(N)$ acts on the original vector by a scalar. In the first moment it gives the pair-constant term in [local §3](local.md), tending to $\int vf$. In the second centered expression
$$
  \langle d\Gamma(M_f)^2\rangle_P-\langle d\Gamma(M_f)\rangle_P^2
  =\langle d\Gamma(R)^2\rangle_P-\langle d\Gamma(R)\rangle_P^2
             +\langle d\Gamma([N,R])\rangle_P .
$$
Here we have commuted one occurrence of $d\Gamma(N)$ to the right, using the additive commutator identity.

By (D26) with the entrywise remainder of [plateaux §3](plateaux.md), for $a$ in pair $j$,
$$
     R_{ab}=-\frac1n f(j/n)K_{ab}+O_f(n^{-2} e^{-\kappa|a-b|})
$$
for some $\kappa>0$, with $K=\Delta+[D,X]D^{-1}$ as there. The entries of $K$ decay exponentially. The entries of $[N,R]$ and $R^2$ are $O_f(n^{-2} e^{-\kappa'|a-b|})$ for some $\kappa'>0$, using Lipschitz variation of $N$ and reducing the exponent. Since $\langle d\Gamma(T)\rangle_P=\operatorname{Tr}(QT)$, their contributions tend to zero by (Flat3).

For the remaining second moment, the sum where both operations hit the same column is exactly the $R^2$ contribution. All other terms are simultaneous replacements. In elementary notation for $R_{ab}R_{cd}$ the coefficient of the simultaneous replacements is
$$
                      Q_{ba}Q_{dc}-Q_{bc}Q_{da}.                  \tag{Flat5}
$$
Indeed expand by the two affected column indices using $H_P E=I$ and $Q=EH_P$ or differentiate $\det(I+z H_P R E)$ twice. This formula includes zero for coincident columns.

For every $\epsilon>0$ the absolute value of (Flat5) is at most
$$
                      C_\epsilon e^{\epsilon(|a-b|+|c-d|)}.
$$
If the intervals between the two site pairs, enlarged to whole pair boundaries, overlap or are adjacent, all four sites lie within $|a-b|+|c-d|+4$ of one another. Apply (Flat3) with a smaller exponent. For disjoint separated intervals, each source site selects at most one occupied column of $E$. The simultaneous determinant is zero, or up to sign its numerator is a ground amplitude with at most two interval shifts and with possible restrictions of the count-one pairs to specified intermediate heights. Dropping those restrictions increases the positive sum of leading minors. The two interval moves remain admissible in either order since each changes counts only on its own pairs. Use (Flat2) twice with an enlarged fixed height bound. This proves the claimed estimate. It also bounds the product of the two one-replacement coefficients by (Flat3).

For bounded $|a-b|,|c-d|$, the difference of (Flat5) and $Q_{ba}Q_{dc}$ tends to zero if the two intervals go far apart and the first lies in an expanding constant window as in (Flat3). Indeed perform the second replacement first. If it vanishes by a local zero or duplicate column so does the joint term. Otherwise the coefficient is $Q_{dc}$ times the first replacement ratio in the new exterior vector, now with at most two distant restrictions. To see the signs, keep the same ordering for all untouched columns. The distant basis and ordering changes multiply the two determinants of this last ratio identically. By (Flat3) and its restricted version both first ratios approach the same flat entry. The second coefficient stays bounded.

## 5. Localization of the moments

The mean correction has exactly the empirical form of [plateaux §3](plateaux.md) from (Flat3)–(Flat4). Subtract the same correction for the flat profile, whose limiting integral vanishes. The resulting bounded local sums are uniformly small on sufficiently wide constant windows by exponential truncation and the second part of (Flat3). Thus for every $\epsilon>0$,
$$
        \left|\int(EU-v) f\right|
          \le \epsilon\int |f|+C_\epsilon\int \rho_c |f| .         \tag{Flat6}
$$
Here the constants are independent of $f$. Indeed after taking the limit at fixed $f$, the only weights left are $f(j/n)$ times coefficients independent of it. Within fixed distance of a change, counting measure after normalization is dominated by finitely many translates of the measure defining $\rho_c$. Fixed corner neighborhoods disappear. The same coefficient bound outside such neighborhoods applies to every window, by contradiction along sequences with growing window size.

Similarly the limiting variance is bounded by
$$
      \operatorname{Var}\left(\int U f\right)
       \le \left(\epsilon\int |f|+C_\epsilon\int \rho_c |f|\right)
                                               \int |f| .         \tag{Flat7}
$$
Indeed in the second centered expression use the difference between (Flat5) and the product. The uniform exponential estimates allow replacing both $R$ entries by the leading terms with total error $o(1)$ and truncating to two bounded displacements at a cost at most $\epsilon(\int |f|)^2/2$ in the limit. For any fixed distance cutoff between the two intervals, the close pairs at these bounded displacements contribute $O_f(1/n)$. For the others the difference of the determinant coefficients is uniformly as small as desired by increasing both the window size and the separation cutoff, by the last paragraph of §4. The pairs still to count have their first interval within a bounded distance of a change or an endpoint. This gives (Flat7) by the same translates argument as for (Flat6).

Both bounds extend by density to $L^1(0,1)$, since the functions $U,v,\rho_c$ are uniformly bounded. Apply them to tests supported on $\{\rho_c=0\}$, let $\epsilon$ decrease to zero and take a countable dense family there. This proves (Flat1). By equivalence of laws the same holds with a finite opposite end.

In particular if the number of changes on this end is $o(n)$, the profile for either sign is deterministic on the whole end and the two signs agree. The squeeze and trace argument in [two-level §3](two-level.md) now gives the same deterministic trace for the original law. It needs only the common deterministic profile in the two comparison laws and the bound on the opposite data. The opposite end can be treated separately.
