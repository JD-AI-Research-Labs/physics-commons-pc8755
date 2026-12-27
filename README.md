# PC-8755 · What remains at the boundary of the six-vertex height field?

**Partial solution to [Physics Commons PC-8755](https://openrsi.foundation/openrsi-physics/commons/p/PC-008755/).** The question asks for the zero-Dirichlet Gaussian free field (GFF) limit after centring, for arbitrary uniformly bounded admissible heights at the boundary. We work in the isotropic regime $a=b=1,c\ge1,\Delta\in I_{\rm CI}$ of [Averous et al.](https://arxiv.org/abs/2610.07454). Write $G$ for the Dirichlet Green kernel with logarithmic coefficient $1/(2\pi)$.

## Results

For every such sequence we obtain subsequential limits of the **uncentred** field of the form
$$
             \sigma\Gamma^D+H,\qquad
             \sigma^2=2/\arccos\Delta .
$$
Here $\Gamma^D$ is a zero-Dirichlet GFF independent of a bounded random harmonic function $H$. This holds jointly in law and moments on compactly supported finite-energy measures, and at the level of all correlations of distinct points, locally uniformly off the diagonals. The harmonic part is allowed to vary with the subsequence. Its covariance is either identically zero or strictly positive at **every** pair of interior points.

Thus the entire centred convergence in the question reduces to checking the Green covariance at **one pair** of distinct interior points, or the variance of **one** nonzero nonnegative interior test. An equivalent boundary test is vanishing variance of the average around a conformal circle approaching the wall, taking the mesh limit first. The means need not converge.

We prove the centred convergence if, off a closed set of prime ends of harmonic measure zero, the data are eventually constant locally on the circle. This allows unbounded numbers of changes and arbitrary bounded behaviour near the exceptional set. The condition may hold only after further extraction on each subsequence. With a fixed profile we identify the uncentred limit as well. If a positive fraction of the boundary remains uncertain, we bound the error by harmonic measure and prove a trace comparison and a necessary crossing condition for any failure of the conjecture.

**Arbitrary walls for $\Delta\ge0$ within the stated regime.** For $1\le c\le\sqrt2$ and $\Delta\in I_{\rm CI}$ we prove the centred convergence for **all** the bounded data and Carathéodory approximations in the question, without any restriction on the geometry of the boundary. The proof compares two independent height functions, sometimes displacing one by a single lattice step. At almost every boundary point the trace is deterministic and unchanged by bounded remote completions on the same sequence of domains. This last assertion is on a common extraction and for any fixed countable list of completions. It concerns local dependence, without assuming convergence of the means.

For $c>\sqrt2$ in the stated regime we obtain an [integer constraint](displaced.md) on the width of the trace envelope. It is the gap between the largest essential upper endpoint and the smallest essential lower endpoint over the specified family of completions. In fact all the listed traces [agree modulo one](congruence.md) almost surely at almost every common point. Positive integer gaps are still possible under this test.

**Effective boundary values at the free-fermion point.** At $\Delta=0$, so $c=\sqrt{2}$, we prove the centred convergence for **every** uniformly bounded admissible profile on axis-aligned rectangles, and on bounded simple rectilinear polygons with aligned grid rounding as specified in [the polygon theorem](bands.md). No bound on the number of changes is required. The variance parameter is $4/\pi$. Along any subsequence with weak-* convergence of the wall data on each side, the uncentred limit adds precisely their deterministic harmonic extension. We also obtain a local result on true straight walls of more general domains.

**Diagonal rectangles.** At $\Delta=0$ we also prove centred convergence with **arbitrary uniformly bounded admissible data on all four sides** of [rectangles rotated by $45^\circ$](all-sides.md). Neither side lengths nor corner locations require a parity convention. On a given side the deterministic trace along an extracted subsequence depends locally on the data there. For ordered profiles a positive density of increases gives a [strictly larger trace](bounded.md) almost everywhere that this density is positive.

The arithmetic wall mean need not describe the uncentred limit. For a pulse every six wall sites it is $1/3$, whereas the [effective height](exact.md) is approximately $0.452444$. For every bounded diagonal profile, limiting [local window frequencies](windows.md) determine that height. A [single continuous function](continuous.md) of the word gives the trace by averaging. Using windows of radius $s$ costs $O(1/s)$ in this rule. For two stationary laws coupled with disagreement probability $\epsilon$ at a site, the effective heights differ by at most $C\epsilon(1+|\log\epsilon|)$. Where changes have zero limiting density the trace equals the weak limit of the heights by [the flat-window result](flat-windows.md).

**Prescribed and free vertices.** These diagonal results extend to [mixed end data](mixed-input.md) with one or two steps between successive prescribed heights. This permits interior pins as well as exposed walls obtained by deleting unmarked outer vertices under the conditions in [the four-side result](mixed-final.md). The window rule uses both marks and values. With a fixed pattern of marks the strict comparison holds for ordered data.

For **every periodic mixed word** the height follows from [two finite determinants and a branch rule](phase.md). For instance, fixing the repeating word $(0,1,0,1)$ at every vertex gives $3/4$. Leaving the first 1 of each period free gives
$$
     1-\frac2\pi\arctan\big(2(\sqrt2-1)\big)\simeq 0.559564.
$$

**Diagonal polygons.** At the free-fermion point the result for all bounded profiles extends to [simple polygons with sides in the two diagonal directions](cap-trace.md), including reentrant corners. Here round each supporting line consistently to an even grid coordinate as in [the geometry](caps.md). There is no restriction on the number of changes of boundary height. Each open side uses the same local trace rule as a rectangle. A cut through the polygon can now cross a true wall and an opening on the same line. We sum over the configurations on the opening, including correlations among them.

**Integer rounding and local walls.** [The integer version](integer.md) of the diagonal polygon theorem allows both parities, including mixed words. More generally the [trace on an open straight wall](more-edges.md) at the free-fermion point depends only on the data there, even when the rest of the domain is arbitrary. This requires actual straight lattice neighborhoods on compact parts of the wall. It gives the weak-* trace on ordinary axial walls and the local word rule on diagonals. The centered theorem follows whenever these intervals cover the boundary up to harmonic measure zero, in particular on [polygons with both kinds of sides](more-edges.md) under the stated local approximation assumptions.

**What is open.** For $c>\sqrt2$ we do not exclude a random $H$ under general bounded boundary data. The tests used here have compact support in the domain, as specified in [the decomposition](split.md).

## Proof and reproduction

1. [Cutting to an even domain](even.md) includes the interaction across the cut.
2. [Subsequence decomposition](split.md) uses a discrete midpoint inequality to pass moments, removes pair singularities and reconstructs $H$ by harmonic averages.
3. [Boundary zoom and variance tests](zoom.md) give the one-pair criterion and the limiting field near almost every prime end.
4. [Local trace comparison](arcs.md) proves the convergence result for arbitrary numbers of changes concentrated near a null set. [Quantitative bounds](width.md) give errors in covariances, higher moments and Wasserstein distance, and a response formula for signed linear forcing.
5. [Bulk crossings of two copies](replica.md) and [the necessary boundary crossings](strip.md) give a separate consequence of a random trace. In a conformal zoom, a positive difference of trace values would force a long sign connection inside an arbitrarily thin strip with probability tending to one under suitably selected exterior conditions of probability bounded away from zero. These two notes are not used in steps 1–4.

For the result with **arbitrary walls**, continue from steps 1–5 with the [large-level bound](high-crossings.md) and [wire representation](shoulders.md). The [approach to a rough wall](rough-reach.md) needs two separated opportunities to reach a level perimeter. The [wire trials in a conformal chart](rough-rings.md) and [comparison with a low exterior](rough-steps.md) turn this into a connection from each of two boundary intervals into the bulk. The [one-step displacement](displaced.md) uses these connections to enclose a test near the wall. This proves the zero-width or integral-width conclusion, depending on $c$. [Keeping a distant observation](congruence.md) localizes the integral constraint to each individual trace. The argument uses the planar spin identity from [disks §1](disks.md) and the bond crossing inputs. It does not require the determinant calculations.

The remaining steps concern the effective trace at $\Delta=0$.

6. [Row transfer](rows.md) derives the determinant and interpolation formulas at $\Delta=0$. [Opposite phases](opposite.md) gives a separate variant when the two vertical sides alternate out of phase. The main polygon proof only needs the synchronized case.
7. [The overlap estimate](overlap.md) controls different initial and final rows. [The rectangle proof](ends.md) follows the low frequencies all the way to a prescribed row. Comparison removes the restrictions on the other three sides.
8. [The polygon proof](bands.md) extends the argument to random end rows inside a domain. It suffices to have a band whose two side walls are actual boundary columns.

9. [Diagonal transfer](diagonal.md), [periodic interpolation](period.md) and [boundary modes](diagonal-modes.md) cover reflection-symmetric increments. [Separated changes](defect.md) and [current estimates](currents.md) allow a positive density of irregular modifications.
10. [The general angle criterion](criterion.md) and [a local formula](local.md) describe the trace under uniform invertibility. The [pulse example](pulse.md), [exact formula](exact.md) and [explicit gap of six](six.md) illustrate the difference from an arithmetic average.

11. [Minor bounds](subexp.md), [Gaussian slice coordinates](bosons.md) and [the entrance law](entrance.md) apply to any bounded diagonal ends. [A four-point identity](quantized.md) shows that in each comparison model only multiples of two could remain as random differences of the entrance profile.
12. [Plateau estimates](plateaux.md) and [the binary theorem](two-level.md) remove the randomness and match the signs for two levels. [Two weights](weights.md) and [strict comparison](strict.md) prove a local strict increase.
13. [Flat windows](flat-windows.md) give the first and second moments where changes have zero density. [The three-level proof](three-level.md) combines this with strict comparison and quantization.

14. [Sharper interval bounds](power.md) and [the general strict increase](jensen.md) handle every bounded wall. A positive local difference operator bounds the high tail of a product of two cofactors. Sampling and Jensen's formula for two analytic polynomials control its low tail.
15. [Induction on the range](bounded.md) proves determinism, locality and strictness simultaneously. [The four-side argument](all-sides.md) allows unrestricted bounded heights on every side of a diagonal rectangle.

16. [Polynomial bounds](polynomial.md) and [a rank-one comparison](rank.md) quantify the influence of the exterior on a common segment. [Localized tests](packet.md) give an estimate independent of the total width, using occupation statistics at several positive times.
17. [Window averages](windows.md) give a rule for every wall with limiting local statistics. A [dyadic series](continuous.md) yields a continuous function, quantitative stability and strict comparison under ordered stationary couplings.

18. [Transfer with pins](mixed-input.md), [mixed end estimates](mixed.md) and [the mixed trace proof](mixed-final.md) give the extension to prescribed and free vertices. [The window rule](mixed-rule.md) determines the trace in this setting.
19. [An alternating end](checker.md) gives the first pinned example. [The periodic formula](phase.md) gives the general evaluation, including the integer part of the height.

20. [The hyperbolic integral](plateau-ratio.md) gives a projection bound for growing wall heights. [Examples at the corners](plateau-growth.md) show that the linear growth of its exponent, including the leading slope, is necessary.
21. [Polygon geometry](caps.md) gives a determinant representation of the region beyond a cut. [Height bounds on disks](disks.md) control moments even when two copies of that region are attached to a short strip. [Compactness for a cap](cap-graphs.md) uses these estimates to prove the damped bounds and a growth bound on every graph entry.
22. [Local end statistics](cap-ratios.md) compare insertions near a true wall to those at a deterministic end. [The trace proof](cap-trace.md) combines the preceding estimates for smooth tests supported strictly inside that side and then treats the physical polygon.

23. [Integer positions and changes of parity](integer.md) allow mixed diagonal sides and more general rounding.
24. A separate local proof uses [large-level crossing bounds](high-crossings.md), [arches from a prescribed wall](shoulders.md) and [connections reaching that wall](connector.md). [Ordering within a random arch](straight.md) identifies the trace on an open diagonal edge in an arbitrary surrounding domain. [Axial arches](axial-arches.md) and [the two extensions](more-edges.md) handle mixed diagonal marks and ordinary axial walls. This second route uses the rectangular results and local moment and comparison arguments. It does not need a cap representation of the surrounding domain.

All limiting arguments are analytic. The [shift check](check_shift.py) tests both detours and the unmatched diagonal signs using only Python's standard library. The optional [row](check_rows.py), [diagonal](check_diagonal.py), [cap](check_caps.py) and [mixed cap](check_integer.py) checks use the Python standard library. The [pulse diagnostic](check_pulses.py), [cofactor checks](check_jensen.py), [frequency checks](check_packet.py), [mixed signs](check_mixed.py) and [periodic values](check_phase.py) use NumPy. The [research record](log.md) lists the inputs, checks and limitations. The proofs are offered for expert review.

Jacob Damböck initiated the project and authorized autonomous research. OpenAI Codex (GPT-6) and collaborating agents performed the research, derivation, writing and checks. [Licensing](LICENSE.md) covers the original text, results and code.
