# Reaching a straight wall

Use two independent height fields, with the wall at $t=0$ in [cell units](shoulders.md). Ordinary paths use spokes, equivalently the original nearest-neighbor steps. Write
$$
     B_s(u)=[u-s,u+s]\times[0,s],\qquad D=(h_1-h_2)/2.
$$
Assume that the two domains contain $B_{4s}(u)$ on the inside of a true straight wall along its base, with no other exterior sites in this half-square. We take $s\ge1$ integral and $u$ a wall corner. For an integer $M>0$ let $T_M(s,u)$ be the existence of an ordinary path from a wall corner to the top of $B_s(u)$, within that half-square, on which $D\ge-M$.

## 1. Two flat disks

Consider even domains with perimeter height zero throughout. Let $q_M(s)$ be the supremum of the failure probability of $T_M(s,u)$ over both such domains, with the stated geometry. Then
$$
                  \lim_{M\to\infty}\sup_s q_M(s)=0 .               \tag{Reach1}
$$
This uses the strength of the [bulk upper bound](high-crossings.md) at a **fixed** ratio of scales. We do not sum errors over an increasing number of scales.

Fix a large integer $R$ and suppose first $s\ge100R$. Take $b=\lfloor s/R\rfloor$ and two child centers $u_i$ at the wall corners nearest $u\pm s/2$. For each of the two fields use the [wired arches (Arch1)](shoulders.md) in both windows at $u_i$, between radii $5b$ and $\lfloor s/5\rfloor$. Except with probability $O(R^{-\alpha})$ all four exist. Condition on the four outermost arches in those windows and their exteriors. The interior laws at the two children are independent by regeneration, and each consists of a pair of independent flat domains containing the required $4b$ neighborhoods. The probability of simultaneous failure at the two children, including the cost of the missing arches, is at most
$$
                         q_M(b)^2+O(R^{-\alpha}).
$$

In the two child columns take ordinary horizontal crossings of the slabs
$$
   [u_i-2b,u_i+2b]\times[b/3,2b/3]
$$
and vertical crossings in
$$
   [u_i-b/2,u_i+b/2]\times[b/5,s]
$$
at $D\ge-M$. Each child success then extends to the top of the parent. These are geometric crossings: a path traverses the indicated coordinate range and stays in the indicated transverse interval. They may extend a little at their ends. Use the horizontal paths strictly between the two displayed levels by a fixed fractional margin if necessary, extending them a little in the horizontal direction. Take the vertical paths from below $b/3$ to strictly above $s$ and truncate at the first contact with level $s$. Ordinary steps have the planar intersection property, and level $s$ is visited at an actual site because the mesh in the height coordinate is $1/2$. Thus the intersections connect in the original graph and the continued path remains inside $B_s(u)$. These extra crossings are in the common interior with room comparable to $s$ for fixed $R$. By (HC1) their total failure probability tends uniformly to zero as $M\to\infty$, for fixed $R$. One may for example use the corner square lattice with one unit of slack in the level, expanding each crossing back to the spokes and keeping the above margins. Rounding causes no problem, and bounded sizes are immediate from the unit-step bound to the wall.

Consequently
$$
             q_M(s)\le q_M(\lfloor s/R\rfloor)^2
                              +C R^{-\alpha}+o_{M\to\infty;R}(1).
$$
For $s<100R$ the left side vanishes for sufficiently large $M$ by the wall values and the unit-step rule. For any $0<\delta<1/2$ first take $R$ large and then $M$ large so the two errors total at most $\delta/2$. Induction on integer $s$ now gives (Reach1).

## 2. A comparison rectangle

Let the physical field $h$ have bounded admissible deterministic boundary heights, bounded by $K$, in an arbitrary simply connected planar height domain. Assume a fixed open straight diagonal segment is a genuine wall, with a fixed macroscopic half-rectangle on its inward side. More precisely we use the geometry of the previous sections on all compact portions of this segment, with cell widths proportional to the inverse mesh. Choose a smaller rectangle on the inside, with its bottom on this wall and its other sides strictly inside the domain except at the two bottom corners. Its sides follow the cell lattice. Choose the center of the bottom as horizontal origin and normalize the rectangle to approach
$$
                       [-6,6]\times[0,6].
$$
All macroscopic positions may be rounded by a bounded number of steps. On the central interval $[-1,1]$ keep the same heights at all bottom corners. Everywhere else on the rectangle boundary prescribe a large common even $H$, except that the transition from the central data uses the following upward extension. Continue to the left and right by steps of $+2$ until reaching $H$, staying at $H$ thereafter. This need only use a bounded number of cells. Call the independent physical field on the rectangle with these data $g$. Here we use height parity even on the wall, after a shift if necessary.

The prescriptions are admissible and dominate the original heights at all common bottom corners **where the original heights are prescribed**. Indeed a change along one cell side has magnitude at most two and $H>K$. The distance inequalities across the other sides are automatic since the only nonconstant values have macroscopic separation from them. At each of the two shoulder points $u$ near $\pm4$ we claim the following. For any $\delta>0$ we may choose $H$ sufficiently large and then $a>0$ sufficiently small, both fixed, such that with probability at least $1-\delta$ for all sufficiently small meshes there is an ordinary path in $B_s(u)$ from the wall to its top on which
$$
                    g-h\ge4,\qquad s=\lfloor a/\text{mesh}\rfloor .
                                                                    \tag{Reach2}
$$
Here and in this expression take the mesh in cell units. The same choices work for both shoulders.

For the comparison from above on $h$, first consider the all-zero law on the even subdomain obtained by the deletion comparison of [even §2](even.md). The true diagonal wall is locally unchanged, since all its exposed sites are already even. Shift that reference by a fixed even $K'$ sufficiently far above $K$. The shifted law dominates $h$ on the retained sites, so it suffices to obtain (Reach2) with this replacement. The paths near the shoulder only use retained sites.

For $g$ we use a lower comparison. Choose a fixed negative even level below $-K-4$ for the central plateau up to distance two from the origin. On each side let the data rise in steps of two from that level to $H$ between distances two and three, at fixed mutually separated radii depending on $H$. Use the same radii, up to rounding, on the two sides. Take the remaining perimeter at height $H$. This is an admissible lower profile for sufficiently fine meshes, so the resulting field is dominated by $g$. Both comparisons preserve independence between the two samples as the events are monotone in opposite orders.

Take $M$ in (Reach1) for failure probability at most $\delta/3$, then take $H\ge K'+2M+4$. In the two comparison fields use (Arch1) about $u$, between radii $5s$ and a fixed small macroscopic radius, for example $1/4$. The failure probabilities are at most $\delta/3$ each by choosing $a$ after $H$. Behind the two outermost arches the fields, after subtracting their respective levels $H,K'$, have independent all-zero laws. These contain $B_{4s}(u)$ as required and the event of (Reach1) gives (Reach2). This proves the claim without requiring a rate for the arch estimate in the growing plateau height.
