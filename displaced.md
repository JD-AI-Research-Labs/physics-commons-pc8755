# Arbitrary walls by a one-step displacement

Use the model and hypotheses of [the harmonic decomposition](split.md), in particular $a=b=1$, $c\ge1$ and $\Delta=1-c^2/2\in I_{\rm CI}$. This note uses [the shoulder connections](rough-steps.md) and [the bulk crossing lemma](replica.md). We do not change the discrete domain by a smooth approximation.

For $1\le c\le\sqrt2$ we prove that the centered convergence in (S1)–(S2) holds with **no harmonic remainder**. For the other parameters we prove an integral-width constraint on possible boundary traces. The parameter restriction in the stronger assertion comes from the probability $p=1-c^{-2}$ of retaining an agreement on a diagonal.

## 1. Completions and widths

Write $G$ for the original discrete domain, using the height sites as vertices. In the upper half-plane coordinates of [the zoom](zoom.md) label exposed sides by the images of their midpoints under the normalized discrete maps. The short-path bound of [arcs §1](arcs.md) applies in the spherical metric. In particular all labels on a fixed bounded number of steps of the same bank agree to $o(1)$. Two different banks at small Euclidean distance need not have similar labels.

Fix the given sequence of words $\zeta$ on the boundary. Include the given law and any countable list of other bounded admissible deterministic completions on the same sequences of domains. A completion on an open interval agrees with the given words on every compact subinterval for all sufficiently fine meshes, reading the labels of the exposed sides. The uniform bound may depend on the completion. For every closed interval $J$ with rational endpoints add the completions on its interior given on the perimeter by
$$
       \zeta_{J,L}(v)=
       \max\big\{-L+\epsilon_v,\
                   \max_{w\in J}\{\zeta(w)-{\rm dist}_G(v,w)\}\big\}. \tag{Wall7}
$$
Here $w\in J$ means that at least one of its exposed sides has label in $J$, $L$ runs over sufficiently large even integers, and $\epsilon_v=0,1$ gives the parity. The maximum over an empty set is ignored. The formula on all sites extends the boundary values, since the functions in the maximum are 1-Lipschitz with common parity.

On a common subsequence take (S1) for every member of this list. At a real boundary coordinate $x$ use all members with $x$ in their open intervals of agreement. Write $b(x)$ for the supremum of the essential upper endpoints of their random trace laws at $x$, and $a(x)$ for the infimum of the essential lower endpoints. These measurable functions are bounded almost everywhere by the bounds on the **original** heights, by [the local bounds](arcs.md). We will show
$$
 \begin{split}
   b-a&=0                  && \text{a.e. if }p\le1/2,\\
   b-a&\in\mathbb Z        && \text{a.e. in general}.
 \end{split}                                                       \tag{Wall8}
$$
This formulation concerns the width of the envelope. The second line by itself does not say that all possible values lie in one coset of the integers.

At a simultaneous Lebesgue point $x$ of $a,b$ satisfying (T1) for every member, suppose that an integer $k\ge0$ satisfies
$$
                k<b(x)-a(x)<k+d,\qquad
         d=\begin{cases}2& p\le1/2,\\1& p>1/2.\end{cases}           \tag{Wall9}
$$
Choose two completions with independent samples $h_1,h_2$ such that
$\mathbb P(U_1(x)-U_2(x)>k)>0$. Their words agree on a neighborhood of $x$ for sufficiently fine meshes.

## 2. Signs for a displaced pair

Fix one ordinary lattice step $e$. Write $v$ for a lattice vertex and put $s=0$ if $k$ is even, $s=e$ if $k$ is odd. Consider
$$
          \Omega_s=G\cap(G+s),\qquad f(v)=h_2(v-s)+k,\qquad
                        D=(h_1-f)/2 .
$$
The parity matches. In the case $s=e$, mark the sites of $\Omega_s$ at which $v$ or $v-e$ is a boundary site of $G$. For $s=0$ mark just the boundary. Fix both heights on the marked sites. For $s=e$ fix also the heights in the respective nonoverlapping parts. Every vertex of $G$ missing from $G+e$ is a boundary site of $G$, and the analogous fact holds in the other direction. The unmarked sites have all four ordinary neighbors in $\Omega_s$.

At any marked site near the agreement interval,
$$
                               D\le0.                            \tag{Wall10}
$$
Indeed when $s=e$, one of the endpoints of the step from $v-e$ to $v$ has the same prescribed value in the two original samples. The other height differs from that prescription by one in the relevant sample, and $k\ge1$. Here and below “near” means in a compact subinterval with fixed margins, allowing bounded-step errors in its labels.

Condition further on the sum and on $|D|$. The common ordinary constraints and complete plaquettes give the component signs of [strip §1](strip.md). An ordinary nonzero component already meeting a marked site has fixed sign. For the remaining components we must check unmatched plaquettes. They occur only when $s=e$. A square in one field alone with an unmarked vertex $v$ must have its opposite vertex $w$ absent from the other domain, as both intermediate vertices belong to both. The only possible variable contribution of this square is the diagonal weight of $v,w$, since the two intervening vertices neighbor the missing site and hence are marked.

* If the square is in the first field only, then $w-e\notin G$. Necessarily $w=v-e+e'$ for a unit perpendicular step $e'$, since in the other direction $w-e$ would be an intermediate vertex in $G$. Thus $u=w+e$ is intermediate and $w$ is a true boundary site of $G$. For $v$ in a nonzero component not yet pinned, $D(u)=0$. Write $r=h_1(u)=f(u)$. At agreement locations $h_1(w)=h_2(w)=r-k\le r-1$.
* If the square is in the second field only, then $w\notin G$ and $w=v+e+e'$ by the same reasoning. Now $u=w-e$ is intermediate and is a true boundary site of $G$. At agreement locations $f(w)=h_2(u)+k=h_1(u)+k=r+k\ge r+1$, again with $D(u)=0$.

In both cases the two heights at $v$ have unordered values $r-1,r+1$. The extra factor $\exp(-(\log c)(z(v)-z(w))^2/4)$ for the field $z$ having the square favors the **negative** sign of $D$ or is indifferent. No additional ordinary constraint is needed. Elsewhere the extra factor could favor either sign.

Represent each such factor by the lesser weight plus the nonnegative difference times the indicator of its favored sign. An active second term gives a pin of that sign at $v$. Common nonzero diagonal bonds are retained on agreement using independent uniforms below $p$, as in strip §1. This gives independent fair signs on the remaining free components conditional on the sum, absolute difference, retained graph, extra pin choices and prescribed signs. In particular **no positive pin** occurs near the agreement interval. For other displaced pairs with matching parity but changed boundary data the sign construction still holds, with both signs of extra pins allowed. The locations of possible extra pins do not change.

## 3. A thin crossing

Use a zoom about $x$ of scale $\rho$ as in (T2). Paths in the overlap are drawn in the chart of the original first domain. A red path uses sites $D>0$, ordinary steps and diagonals of common complete squares with fresh independent uniform below $p$. Take two strips above $[-40,-20]$ and $[20,40]$ at heights between zero and a small fixed $\epsilon$. For one of these strips the probability of a horizontal red crossing stays bounded below independently of $\epsilon$, along suitably chosen zooms and meshes. One can require that all its vertices are unmarked.

We detail the application of [strip §§2–4](strip.md). Compact test limits in the zoom are unchanged by translating a single sample by a lattice step. At fixed zoom this follows by translating the smooth test weights, using positive association and bounded compact-test moments as in [straight §3](straight.md). All compact physical test supports eventually lie in both domains. Thus (B2) holds with $M=(U_1(x)-U_2(x)-k)/2$ for the test over a gap between the strips and a distant test beyond a large exterior half-disk. In particular the free components missing the distant patch contribute to the first test with second moment at most the test-difference second moment. This follows by conditional variance with the signs of §2. On the distant test exceeding a fixed positive continuity threshold of positive limiting exceedance probability, with negligible exceptions a red path goes from the first test either to the distant one or to a positive pin. All possible pins are within bounded graph distance of true boundary sites in the original chart. The short-path bound and §2 show that a positive pin is outside the working window for sufficiently small $\rho$ and then sufficiently small mesh.

The ordinary negative cap above both strips has property (B1). Its threshold changed by only a fixed amount, the height bounds are fixed, and on compact buffers the one-step displacement does not affect the use of the bulk lemma. The conditioning exterior can be taken separately in each sample with enough common room for the buffered tests, revealing also exterior uniforms. This is separate from the conditional variance calculation above, with no conditioning on signs or pins. A path going to the distant test or a positive pin must cross one strip horizontally if this cap occurs. Thus conditional association of both crossing failures and the cap given the exterior yields exactly the product estimate of strip §4. In particular the smaller of the two conditional failure probabilities tends to zero on the exterior test event in the sense of (B3). This proves the unconditional lower bound by a union bound. In the tested region positive vertices cannot be marked by (Wall10).

The test heights in (B2) shrink after the zoom limits with $\epsilon$ fixed. Consequently we may use $\epsilon\downarrow0$ along a diagonal sequence with $\rho\downarrow0$ and with the crossing probability lower bound fixed. For each chosen $\epsilon$ we can take arbitrarily small fixed $\rho$ and then arbitrarily fine meshes on our common subsequence.

## 4. A weak crossing in the comparison pair

Translate to the center of the selected strip. If necessary adjust the center and scale by a vanishing relative amount so that the central segment $[-1,1]$ has rational endpoints in the original half-plane coordinates. Keep the red crossing over at least $[-8,8]$ and below height $2\epsilon$ after this adjustment. For each fixed zoom the adjusted segment $J$ is fixed before the final mesh limit.

Set $l=k+d$ and let $t$ equal zero for even $l$ and $e$ for odd $l$. Draw a sample $g_0$ with data (Wall7) on the original domain and use
$$
                         g(v)=g_0(v-t)+l\quad(v\in\Omega_t).
$$
Choose $L$ large and fixed as in (Rch3) below, in particular larger than the height bound of the second completion plus two. Since this second completion agrees with the original word on $J$, (Wall7) is bounded above by its boundary data by the unit-step constraints. Couple $g_0\le h_2$ monotonically independently of $h_1$ and the marks. Then the red horizontal crossing provides a *weak* path with $h_1\ge g$ as follows.

* If $d=2$, $s=t$. Keep the same path including its marked diagonals. At each red vertex $h_1(v)\ge h_2(v-s)+k+2$.
* If $d=1$, $s\ne t$. Keep every red vertex. An old unmarked vertex is interior to $G$ and hence belongs to $\Omega_t$. At that vertex the secondary sampling location has moved by one step, so $h_1\ge g$. Convert each red diagonal into two **ordinary** steps. For $s=0,t=e$ one of the two intermediate vertices is $w=v+e$ for an endpoint $v$. Then $w\in\Omega_t$ and
  $$
           h_1(w)\ge h_1(v)-1\ge h_2(v)+k+1\ge g(w).
  $$
  For $s=e,t=0$ use the intermediate vertex $w=v-e$ for an endpoint $v$. The same bound uses $h_2(v-e)$ in the middle. Both alternatives are possible for either diagonal orientation by choosing the appropriate endpoint. The change in the chart drawing is $o(1)$ by the short-edge estimate. At fixed $\epsilon$ use the crossing over $[-7,7]$ with height below $3\epsilon$.

In either case we have an unconditional positive lower bound for a weak crossing for the independent pair $h_1,g$. The event now used is just existence of that crossing, in the indicated geometry, with no reference to the coupling. It is increasing in $(h_1,-g_0)$ and reversed marks when marks are needed.


## 5. Shielding the test

Apply (Rch3) with $m=\lfloor l/2\rfloor$ there and choose $L=H+2m$ in (Wall7). Its comparison field is $g_0+2m$, since the two words agree on $J$. Thus $h_1-g_0\ge 6+2m\ge l+5$ on the resulting paths. On a further sequence of zooms it gives ordinary paths in $G$ from true boundary sites in the two shoulder windows to fixed compact bulk windows above them. In the zoom chart the shoulder paths stay in columns over $[3,5]$ and $[-5,-3]$ below height one, and their terminal windows are compactly inside those columns above the real line. Use spare room at the sides of each column, as in (Rch3). All probabilities are bounded below independently of the zooms and of sufficiently small meshes at each zoom. If necessary use a compact enlargement of the terminal windows after the extraction in (Rch3). Take the path portions from the terminals to the **first** true boundary site of $G$. On all sites of these portions also in $\Omega_t$, $h_1-g\ge4$ by adjacency.

Each such path meets the bottom weak crossing. To see the separation, extend the last site in the direction of a missing neighbor to the corresponding exposed midpoint. This extension stays in the chart column up to vanishing errors. It cannot cross any step of a weak path except by meeting at the terminal wall site. In fact the extension lies along an ordinary half-step, and a weak diagonal always belongs to a complete square. The endpoint at the wall and the initial terminal window are on opposite sides of the weak crossing. Thus there is an actual common vertex. Before the last site the whole path is interior to $G$, so also in $\Omega_t$. Even if the last site itself is missing from $\Omega_t$, the portion from the terminal window up to the meeting lies in $\Omega_t$.

Add ordinary bulk connections at $h_1-g\ge4$ within the columns, surrounding the terminal windows and going up to a horizontal band at heights two to three. Join these by a crossing of that band. One can first use simple surrounding circuits in the columns with spare room around the compact sets and with their lowest points strictly above the bottom weak crossing. The shoulder routes must hit them, and ordinary crossings from inside them to above the upper band give the vertical extensions. All these bulk routes use finitely many buffered tests, by the argument of (B1) in [strip §2](strip.md). The uniform distortion argument there applies to the present fixed compact routes. The two upper connections and lower weak crossing as well as (Rch3) are increasing conditions on $(h_1,-g_0)$ and the reversed marks when used. Consequently unconditional positive association supplies a common lower bound for their joint occurrence.

There is now a closed walk in $\Omega_t$ of nonnegative $h_1-g$ enclosing the entire patch
$$
                      [-1/2,1/2]\times[4\epsilon,1/2] .            \tag{Wall11}
$$
In detail use the bottom weak crossing between its meetings on the left and right, then the two column routes up to the upper connection and the portion of the latter between meetings. Intersections with ordinary steps occur at vertices. In the chart these four pieces run respectively in the bottom, left, right and top bands with their meetings in the corresponding overlaps. The walk has winding number one in absolute value about each point of the patch, by deformation within those bands. Simplicity of the walk is unnecessary. The same separation holds in the original domain by its conformal chart.

Use the conditional signs of §2 on $\Omega_t$ for $(h_1-g)/2$. For $d=2$ give each common diagonal the uniform one minus the weak-path uniform of its **crossing** diagonal. These are independent uniforms independent of the two heights. Since $p\le1/2$, no retained diagonal crosses a used weak diagonal. For $d=1$ the walk is ordinary, so any independent uniforms will do. In either case no negative component meeting the patch can contain a pin. Here are the details for highly irregular boundaries.

* Every marked site is on the site boundary of $\Omega_t$. It has an ordinary step to a missing site. If that missing site belongs to $G$, it has an ordinary step out of $G$ since it is absent from $G+t$. This route from a marked site not on the walk cannot cross the walk. Its final part uses the half-step out to an exposed midpoint.
* Every possible extra pin has a diagonal to a vertex missing from $\Omega_t$, through a square not complete in both systems. No diagonal of the walk can cross it, and an ordinary walk step can meet it only at a vertex. If necessary continue to the exterior of $G$ as above. If the opposite vertex lies outside $G$ itself, the unmatched diagonal can be followed just to the exterior of $G$.
* A negative vertex cannot belong to the walk. Starting anywhere in its negative component, the component paths cannot cross the walk, and the preceding routes go to the exterior, of winding number zero. Indeed the walk is compact in a simply connected domain. This contradicts the nonzero winding at (Wall11) if the component both meets this patch and is pinned.

The event that no component pinned negative meets (Wall11) thus has probability bounded below. It is measurable from the retained graph with its pinned signs. Conditional on the sum, absolute difference, graph and pin data, on this event any nonnegative weighted average of $h_1-g$ within (Wall11) is a nonnegative contribution plus a symmetric variable, by the free signs. We do **not** condition the signs on any of the crossing events. Thus for smooth probability tests $\varphi_\epsilon$ supported strictly within that patch we have
$$
             \mathbb P(\langle h_1-g,\varphi_\epsilon\rangle\ge0)
                                      \ge c_0>0                    \tag{Wall12}
$$
uniformly on the selected sequence, for arbitrarily fine meshes. At each fixed zoom and test one may pull back by the limiting conformal coordinate, since the support maps into the patch with room by kernel convergence.

## 6. The limiting contradiction

Use a fixed smooth horizontal probability weight supported strictly inside $(-1/2,1/2)$ and a vertical smooth probability weight at heights $5\epsilon$ to $6\epsilon$. At each fixed zoom use (S1) for the corresponding completion (Wall7) on the common subsequence. In these limits the Gaussian contributions to the two tests have variances $O(\epsilon)$ independently of the zoom, by the half-plane calculation of (B2).

In the harmonic terms the trace of the first sample is at most $b$ along the central interval. The trace of the second, including the shift, is at least $a+l$ there. The mass of the Poisson kernel outside that interval at the chosen patch is $O(\epsilon)$, and all harmonic terms are uniformly bounded. Integrating the Poisson kernel against the horizontal density gives a density on the central interval bounded uniformly in zoom coordinates. Thus the two harmonic tests are respectively at most $b(x)+o(1)$ and at least $a(x)+l-o(1)$ as $\epsilon,\rho\downarrow0$, by Lebesgue differentiation. Translation to either strip center keeps the whole test and central interval within $O(\rho)$ of $x$ in the original half-plane chart. The estimates hold deterministically outside null sets.

Since $b(x)<a(x)+l$, the limiting probability for the closed event in (Wall12) tends to zero, a contradiction. Each pair of limiting tests here is taken at a fixed positive $\rho,\epsilon$ before making them smaller. The completion may depend on that fixed pair of scales and belongs to the original countable list, so no uniform convergence over the list is required. This proves (Wall8). In fact using the same argument with the upper endpoint of any **one** member in place of $b$ gives the same assertion about that endpoint minus $a$. By adding upper completions obtained from (Wall7) by height reversal one may likewise apply the proof to reflected heights.

For $1\le c\le\sqrt2$ this shows that the trace is deterministic almost everywhere on every common extraction, including the given original sequence. The bounded harmonic function is determined by that trace. Thus after subtracting the actual means the full sequence converges to the Dirichlet field of variance parameter $2/\arccos\Delta$, with the moment and distinct-point assertions of (S1)–(S2). For $c>\sqrt2$ the proof so far requires only that the relevant limiting gap be nonintegral to give a contradiction. It does not exclude positive integral gaps.
