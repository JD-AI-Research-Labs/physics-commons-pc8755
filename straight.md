# Arbitrary surroundings of a straight diagonal edge

Suppose ordinary simply connected face domains converge in the Carathéodory sense, with admissible uniformly bounded deterministic heights prescribed at the exposed sites. Take $a=b=1,c=\sqrt2$. On one open straight limit edge parallel to a diagonal assume the following local approximation. On every compact subinterval the domains have the true straight lattice wall, converging to the limit edge, with a fixed positive inward margin and no other boundaries there. Precisely, in suitable cell coordinates one can work in a macroscopic rectangle based on the straight wall with the geometry in [the wall connections](connector.md), around each point of the open edge. The domain can be arbitrary elsewhere. Shift parity separately along the subsequence being tested.

On any extraction with limiting local word laws on that edge, the trace of the harmonic part in [(S1)](split.md) is almost surely deterministic there, given by [the same local rule as for rectangles](continuous.md). Thus if such intervals cover the boundary up to harmonic measure zero, the centered assertions (S1)–(S2) hold with variance parameter $4/\pi$ and no harmonic remainder. In particular no strip with true walls on its two lateral sides is needed.

## 1. A conditional bulk connection

Continue with the fields $h,g$ in [connector §2](connector.md). For the moment all macroscopic parameters, including the small $a$, are fixed. We will condition on all the heights of both fields in a low central patch
$$
                  [-1,1]\times[0,1/2].
$$
Write $\mathcal O$ for these data. Consider an ordinary path event $B$ defined by finitely many crossing requirements at $g-h\ge4$, in fixed rectangles strictly inside both domains with a fixed buffer from the patch. We use crossings with margins as in [connector §1](connector.md), with transverse overlaps that join the paths. Then
$$
    \lim_{b\downarrow0}\limsup_{\text{mesh}\downarrow0}
                 \mathbb P\big(\mathbb P(B\mid\mathcal O)<b\big)=0.      \tag{Side1}
$$
This is the conditional crossing estimate [(B1)](strip.md) in ordinary coordinates. For clarity, after conditioning, each crossing is increasing in $(g,-h)$ and their joint conditional probability is at least the product, by the lattice condition. Cover each route in the common interior by a bounded number of ordinary rectangular tests with fixed spare room as in [the replica lemma](replica.md). For a single test expose a thickened flower independently in each field, around the test and disjoint from the conditioning patch. Take the flowers with fixed ratios, ensuring each retained domain contains the required larger neighborhood. Their boundary oscillations are tight by [A, Lemma 3.9](https://arxiv.org/pdf/2610.07454#page=20). Their absolute boundary heights are tight as well, since the conditional mean of a compactly supported smooth probability average inside lies between their extrema and that average has bounded second moment. By the replica lemma the conditional probability of the required crossing is bounded below on every fixed bound for these heights. First take the height bound large so the good event has arbitrarily high probability. Conditional Markov for its complement given $\mathcal O$ gives (Side1). This uses a lower bound that may depend on the comparison rectangle and its data through their common height bound.

Take $B$ as follows, rounding coordinates with fixed spare room. At each $u$ near $\pm4$ require a horizontal crossing over the child column, extending from $u-2a$ to $u+2a$ at heights between $a/3$ and $2a/3$. Require a vertical crossing near $u$, within $a/2$ of it, from height $a/5$ to height $3$. Join these columns at heights between $2$ and $5/2$ by a horizontal crossing extending outside both columns. Take $a<1/20$. Every path from [the two events (Reach2)](connector.md) meets its respective horizontal crossing, and the remaining connections follow by planarity. Trim loops and take the portion between the last wall contact on the left and the first on the right, with no intermediate wall contacts.

Consequently $B$ and the two events of (Reach2) imply the event $F$ of a simple ordinary arch from a wall corner in $[-4-2a,-4+2a]$ to one in $[4-2a,4+2a]$, at $g-h\ge4$, otherwise above the wall, contained in $[-5,5]\times[0,4]$, and enclosing $[-2,2]\times[0,3/4]$ against the wall. All paths determining this implication can be chosen above height $3/4$ whenever $|x|\le2$. The vertical events are increasing in the same orders as $B$.

## 2. Ordering inside the arch

For an increasing event $E$ on the central patch, depending on a single field, we have
$$
               \mathbb P(E(h),F)\le\mathbb P(E(g),F).                \tag{Side2}
$$
Choose the outermost qualifying arch. The word outermost refers to inclusion of the region cut off against its base on the wall. The contour and exterior determine this choice by the same outer-envelope argument as in [shoulders §3](shoulders.md). Here include horizontal wall edges between the successive even sites in the drawing solely for closing the cycles. These edges cross no ordinary step. The two endpoint intervals are disjoint, and the outer envelope again has its endpoints in them. It stays in the allowed box and encloses the same prescribed patch. All its non-base edges are qualifying ordinary steps. An alternative protruding outside a proposed maximal arch would yield a larger such arch using only the proposed one and the exterior. Thus conditional on the selected contour and all exterior values for both fields there is no further restriction on the two interiors.

Also reveal the first ordinary neighbors of the arch in the interior. On them $g-h\ge2$ by the unit-step rule. On the common true bottom the prescribed values in $g$ dominate those in $h$. The two conditional interior laws obey the same constraints and interactions with ordered pins. To check interactions at the cut, a diagonal of a complete square from a remaining free site to a strictly exterior site would have the two intermediate vertices on the arch. Its inner endpoint would already have been revealed. Equivalently, all interactions involving any remaining free site meet only sites with the same geometry in the two systems, and with ordered values wherever fixed. Along the base the actual wall is identical. The fields remain conditionally independent and the height lattice comparison gives (Side2), since the extra revealed layer stays off the central patch apart from possible true-wall pins. All arguments are within a fixed neighborhood on which the two domains agree.

## 3. Identification of the trace

Let $U$ denote the deterministic local trace on the central open interval $(-1,1)$ for a bounded rectangle completion of its data. By [the mixed rectangle result](mixed-final.md) and [the local rule](continuous.md), this is also the trace there of the limiting field of $g$ for **every** fixed choice of $H$ in (Reach2). Use a nonnegative smooth test density $f$ supported in that interval. Let $Y_s$ be the average with horizontal weight $f$ and vertical smooth probability weight supported between $s$ and $2s$, obtained by rescaling a fixed test. These are increasing tests belonging to the patch for small $s$. We can use fixed macroscopic coordinates of the limiting wall on compactly supported tests when taking the mesh limit. A shift or rescaling tending to the identity changes such tests by $o(1)$ in the second moment by positive association and bounded means, as in [the polygon proof §3](cap-trace.md).

In the mesh limit and then as $s\downarrow0$, $Y_s(g)$ tends in probability to $\int fU$. The corresponding $Y_s(h)$ tends in distribution to the integral of $f$ against the possibly random trace of $h$. This follows from [(S1)](split.md) and nontangential convergence, with the Green contribution vanishing on the open straight wall. For example compare to the Green kernel after removing just a closed straight subsegment containing the support in its interior, or use a local half-disk and the bounded harmonic correction on a smaller patch. The Green kernel tends to zero at distinct boundary points and is dominated there by a constant plus the integrable logarithm of inverse horizontal separation.

Suppose the latter integral exceeds $\int fU$ with positive probability. Choose a strictly larger threshold $v$ still exceeded with positive probability, and $p>0$ such that
$$
   \liminf_{s\downarrow0}\liminf_{\text{mesh}\downarrow0}
                      \mathbb P(Y_s(h)>v)>p .
$$
Choose the parameters of (Reach2) with failure below $p/32$ at each shoulder, then take $b>0$ in (Side1) with exceptional probability below $p/8$ in the limsup. Except on a set of probability below $p/2$, the conditional probabilities given $\mathcal O$ of both shoulder events are at least $1/2$ by Markov's inequality, and that of $B$ is at least $b$. Conditional positive association and the implication of §1 then give $\mathbb P(F\mid\mathcal O)\ge b/4$ off that exceptional set. Hence
$$
    \liminf_{s\downarrow0}\liminf_{\text{mesh}\downarrow0}
               \mathbb P(Y_s(h)>v,F)\ \ge\ bp/8 .
$$
By (Side2) this is impossible, since $\mathbb P(Y_s(g)>v)$ vanishes in the successive limits. The lower bound follows by reflecting both heights and using the reflected rectangle comparison. Its local trace is the negative of $U$, since reflection of any bounded completion has that trace and the choice of completion has no effect.

A countable separating family of nonnegative smooth tests, then a countable cover by these neighborhoods, proves the assertion. For the centered convergence take further subsequences with limiting local word laws on that countable family of patches, using compactness of the bounded alphabet shift space and the coordinate intervals. The bounded harmonic function in the decomposition is determined by its trace almost everywhere for harmonic measure. On each genuine straight boundary interval the harmonic measure away from its endpoints is absolutely continuous with respect to arclength by local boundary regularity. Thus when the intervals exhaust the boundary up to harmonic measure zero, the harmonic part is deterministic on every such extraction. Subtracting the actual means gives the same centered limit on all subsequences.
