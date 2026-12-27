# Arbitrary bounded diagonal ends

In [the diagonal rectangle](diagonal.md) at the free-fermion point keep both lateral walls at a common even height. Take any uniformly bounded admissible deterministic heights on the two ends. Then the **centered** convergence of [the decomposition](split.md) holds with variance parameter $4/\pi$. No assumption about the number of changes, the local frequencies, the size of the excursions within the given bound or the conditioning of the end matrices is needed.

## 1. Induction statements

We work one end at a time. Use [the entrance laws](entrance.md) with flat distant end at the common lateral height. Subtract that height for the transfer formulas and restore it in reporting the trace. Throughout, take common subsequences at a given width with the relevant limiting graph entries, fields and weak limits. Further extractions for finitely many auxiliary sequences are harmless since conclusions about the original limits are unchanged.

Use **units of two only for the discrete input**, writing $a_j=v_j/2$ for the height at even position $2j$, $0\le j\le n$. Thus $|a_{j+1}-a_j|\le1$ and $a_0=a_n=h$, the common lateral level. Use a fixed integer $K$ with $0\le a_j\le K$ after a common translation. Write $A$ for the end with these data and denote the weak limit of the input in these units by $\bar a$, using intervals of size $1/n$ or equivalently the measures $n^{-1}\sum_j a_j\delta_{j/n}$. We prove simultaneously

* Both signs have the same **deterministic** entrance trace $u_A$ in the original height units.
* If two ends agree on an open interval $J\subset(0,1)$, their traces agree almost everywhere there, even for different lateral levels. Agreement means exact equality of all inputs with $j/n\in J$ for all large widths.
* For ordered ends $A\le B$ including their lateral levels,
$$
       u_A\le u_B\ \text{a.e.},\qquad
       u_A<u_B\quad\text{a.e. on }\{\bar a<\bar b\}.             \tag{Ferm37}
$$

The range $K=0$ is immediate. The binary case $K=1$ follows from [two levels](two-level.md) and [strict comparison](strict.md), including the change of lateral level there. For unordered binary data agreeing on an interval, compare via the pointwise maximum. Assume the three assertions for $K-1$, with $K\ge2$.

## 2. A common short interval and invariance at the corners

Use the ends with entries
$$
           L_j=\min(a_j,K-1),\qquad B_j=(a_j-1)_+ .
$$
Here and below a formula on the whole chain changes the two corner levels and the lateral walls accordingly. Both clipped ends have range in $[0,K-1]$, and $B\le L$. Denote by $\rho$ the limiting density of $0<a_j<K$, extracted as above. Then $\bar L-\bar B=\rho$. For either sign, any random entrance trace $U_A$ of $A$ satisfies almost surely
$$
           u_L\le U_A\le 2+u_B\quad\text{a.e.}
$$
by ordinary order of the one-ended laws and nonnegative sine tests, since $L\le A\le 1+B$. On $\{\rho>0\}$ this interval has diameter less than two by induction. On $\{\rho=0\}$ the trace equals $2\bar a$ almost surely by (Flat1) in [flat windows](flat-windows.md). Indeed every changed pair touches an interior level, so the limiting change density is at most $2\rho$. Two independent traces for the same sign differ by a multiple of two almost everywhere by [quantization](quantized.md). This proves determinism for each sign.

For a fixed sign, two such ends differing at boundedly many sites near the corners have the very same bounds almost everywhere, by locality at range $K-1$ applied to the two clips on each compact subinterval. They have the same densities as well. If the two column spaces share at least $n-1$ dimensions then their traces agree modulo two by [the mixture argument](two-level.md#2-changing-the-lateral-height). The common short interval or the prescribed value on its complement gives equality. This applies to raising one interior level near a corner by one unit and to raising both corner levels and the lateral level together by one unit with identical interiors, whenever admissible. In either operation only one pair count falls by one and another rises by one, and their spaces at counts zero, one and two are nested.

We spell out the corner adjustments. For fixed corners any two admissible inputs differing only within bounded distance of the ends are connected by boundedly many single-site steps through their pointwise maximum. To raise toward an ordered target, follow a strictly lower neighbor from a pending site as long as possible. It too must be pending by admissibility of the target. At a weak local minimum a unit rise is possible. For a change from lateral level $h$ to $h+1$ first prepare both adjacent sites at $h$. Keep the interior beyond distance $K+2$ unchanged and interpolate with unit steps in between. The two corners can now rise simultaneously. Repeating these operations connects any two such ends, even with different lateral levels. Thus for each sign the trace is invariant under all these adjustments.

In particular choose two adjusted ends with the **same interior** and lateral levels zero and one. They can be made with both adjacent sites at zero. Conditioning on the odd sites next to the sides as in [two levels §2](two-level.md) shows that the minus law at the raised sides dominates the plus law at the original sides. The reverse order for the traces follows by the sign comparison at equal sides and corner invariance. Hence the signs agree.

## 3. Locality without any restriction on the exterior

We now know determinism at range $K$. We prove locality at this range by an additional induction. Inside the interval of agreement let the common entries lie in $[r,r+m]\subset[0,K]$. Induct in lexicographic order on $(m,r)$, allowing simultaneous translations of the ambient range and measuring $r$ from its lower endpoint. For $m=0$ use (Flat1).

It suffices to treat ordered ends $A\le A'\le A+1$. Indeed the maximum preserves admissibility and agreement, and an ordered change factors through the ends $\min(A',A+j)$ for $j=0,\ldots,K$. Fix a closed subinterval of positive length strictly inside the agreement interval. Choose a slightly larger closed interval still strictly inside it. On a consecutive index interval $I$ extending a little further on both sides, retain $A$. Outside $I$ add one to all entries including the corners and raise the common lateral level by one. Call this new end $\widehat A$. To ensure admissibility at the two cuts $l,r'$ of $I$, require $a_{l-1}\le a_l$ and $a_{r'+1}\le a_{r'}$. Either cut can be moved by at most $K+1$ sites to achieve this, since every strictly monotone run has bounded length. Keep $I$ inside the agreement interval. Then
$$
                    A\le A'\le\widehat A .
$$
The end $\widehat A$ may have larger range than $K$. Its trace $\widehat U$ for a fixed sign need not yet be deterministic. But $\widehat U-u_A\in 2\mathbb Z$ almost everywhere almost surely by the same mixture argument, since the two cuts change just two pair counts in opposite directions.

Write $H_0=\max(A,1)=1+B$ with $B$ as in §2. Construct $H$ equal to $H_0$ on the slightly larger closed interval and rising as fast as allowed to $K+1$ at both ends of that interval, staying at $K+1$ thereafter. This dominates $\widehat A$ by admissibility and the identical interior of $\widehat A$ and $A$ there. Now $H_0,H$ both lie in $[1,K+1]$. On their agreement interval the new local range, relative to this translated ambient range, is contained in $[0,m-1]$ if $r=0$, and in $[r-1,r-1+m]$ if $r>0$. Either way the auxiliary induction gives $u_H=u_{H_0}$ almost everywhere on the original smaller interval. Thus there
$$
              u_L\le u_A\le u_{A'}\le\widehat U
                         \le u_H=2+u_B .
$$
On $\{\rho>0\}$ the short interval forces $\widehat U=u_A$ by the multiple-of-two property. Elsewhere in that interval the common data of $A,A'$ have zero change density and (Flat1) gives $u_A=u_{A'}$ directly. A countable exhaustion proves locality.

## 4. Local strictness and the field

Suppose $A\le A'$. Order gives $u_A\le u_{A'}$. Assume for a contradiction that $E=\{\bar a<\bar a',\,u_A=u_{A'}\}$ has positive measure. Choose $\lambda>0$ with $\int_E(\bar a'-\bar a)>2\lambda$. For any finite union of open intervals $J\subset (0,1)$ sufficiently close to $E$ in measure the integral over $J$ exceeds $\lambda$. Construct $C$ keeping $A$ outside $J$, including both corners, and using $A'$ inside except for ramps of bounded length at the cuts. Explicitly take the minimum of $a'_j$ and all $a_i+|i-j|$ for indices $i$ outside $J$. This ensures $A\le C\le A'$ and changes at most $O_J(K)$ entries relative to the spliced word.

By [the global increase](jensen.md#4-ordered-comparisons) applied to $A,C$ after subtracting their common lateral height, the integral of $(u_C-u_A)\sin(\pi x)$ is at least $c(\lambda)/\pi>0$ along a further subsequence. Indeed the summed gain in original height units is at least $\lambda n$ for large $n$. The bound is independent of $J$. But $u_C=u_A$ almost everywhere off $J$ by locality and on $E$ by order. Each trace lies in $[0,2K]$ by comparison with constants. The integral is therefore at most $2K|J\setminus E|$, a contradiction by approximation in measure. This completes the induction.

Apply the result separately at each end. The equivalent weighting for a finite separation in [entrance §3](entrance.md) leaves a deterministic trace unchanged. As in [two levels §3](two-level.md), the stochastic squeeze, uniform moment bounds and separated-compact covariance argument then give deterministic traces in the physical law. The lateral walls are constant, so the subsequential harmonic shift disappears after centering. This proves the claimed convergence.
