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

**Free-fermion point.** At $\Delta=0$, so $c=\sqrt{2}$, we prove the centred convergence for **every** uniformly bounded admissible profile on axis-aligned rectangles, and on bounded simple rectilinear polygons with aligned grid rounding as specified in [the polygon theorem](bands.md). No bound on the number of changes is required. The variance parameter is $4/\pi$. Along any subsequence with weak-* convergence of the wall data on each side, the uncentred limit adds precisely their deterministic harmonic extension. We also obtain a local result on true straight walls of more general domains.

**New diagonal results.** At $\Delta=0$, on rectangles rotated by $45^\circ$ with zero lateral heights, we prove centered convergence whenever each of the other ends uses [three consecutive even levels](three-level.md) containing zero. Each triple may be used independently and heights can change arbitrarily often. For [binary profiles](strict.md), increasing on a positive density of sites strictly increases the effective trace where that density is positive. We also obtain convergence for [arbitrary bounded end heights with sublinearly many changes](flat-windows.md). These end conditions can be mixed. In the last case the effective trace is the weak limit of the heights whenever it exists.

**Other diagonal profiles.** Still at $\Delta=0$, consider rectangles rotated by $45^\circ$ with zero lateral heights. We prove centred convergence under a [uniform singular value condition](criterion.md) on the other two walls. This includes arbitrary placements of height-two pulses on an otherwise zero end, separated by at least six steps in the list of wall sites. More generally, local window frequencies determine the effective trace under the condition. The arithmetic wall mean can fail to give the correct uncentred limit. For a pulse every six wall sites it is $1/3$, whereas the [effective height](exact.md) is approximately $0.452444$.

**What is open.** We do not exclude a random $H$ for arbitrary approximations of general domains, or for general oscillatory profiles at other values of $\Delta$. The tests used here have compact support in the domain, as specified in [the decomposition](split.md).

## Proof and reproduction

1. [Cutting to an even domain](even.md) includes the interaction across the cut.
2. [Subsequence decomposition](split.md) uses a discrete midpoint inequality to pass moments, removes pair singularities and reconstructs $H$ by harmonic averages.
3. [Boundary zoom and variance tests](zoom.md) give the one-pair criterion and the limiting field near almost every prime end.
4. [Local trace comparison](arcs.md) proves the convergence result for arbitrary numbers of changes concentrated near a null set. [Quantitative bounds](width.md) give errors in covariances, higher moments and Wasserstein distance, and a response formula for signed linear forcing.
5. [Bulk crossings of two copies](replica.md) and [the necessary boundary crossings](strip.md) give a separate consequence of a random trace. In a conformal zoom, a positive difference of trace values would force a long sign connection inside an arbitrarily thin strip with probability tending to one under suitably selected exterior conditions of probability bounded away from zero. These two notes are not used in steps 1–4.

6. [Row transfer](rows.md) derives the determinant and interpolation formulas at $\Delta=0$. [Opposite phases](opposite.md) gives a separate variant when the two vertical sides alternate out of phase. The main polygon proof only needs the synchronized case.
7. [The overlap estimate](overlap.md) controls different initial and final rows. [The rectangle proof](ends.md) follows the low frequencies all the way to a prescribed row. Comparison removes the restrictions on the other three sides.
8. [The polygon proof](bands.md) extends the argument to random end rows inside a domain. It suffices to have a band whose two side walls are actual boundary columns.

9. [Diagonal transfer](diagonal.md), [periodic interpolation](period.md) and [boundary modes](diagonal-modes.md) cover reflection-symmetric increments. [Separated changes](defect.md) and [current estimates](currents.md) allow a positive density of irregular modifications.
10. [The general angle criterion](criterion.md) and [a local formula](local.md) describe the trace under uniform invertibility. The [pulse example](pulse.md), [exact formula](exact.md) and [explicit gap of six](six.md) illustrate the difference from an arithmetic average.

11. [Minor bounds](subexp.md), [Gaussian slice coordinates](bosons.md) and [the entrance law](entrance.md) apply to any bounded diagonal ends. [A four-point identity](quantized.md) shows that in each comparison model only multiples of two could remain as random differences of the entrance profile.
12. [Plateau estimates](plateaux.md) and [the binary theorem](two-level.md) remove the randomness and match the signs for two levels. [Two weights](weights.md) and [strict comparison](strict.md) prove a local strict increase.
13. [Flat windows](flat-windows.md) give the first and second moments where changes have zero density. [The three-level proof](three-level.md) combines this with strict comparison and quantization.

All limiting arguments are analytic. The optional [row](check_rows.py) and [diagonal](check_diagonal.py) checks use the Python standard library. The [pulse diagnostic](check_pulses.py) uses NumPy. The [research record](log.md) lists the inputs, checks and limitations. The proofs are offered for expert review.

Jacob Damböck initiated the project and authorized autonomous research. OpenAI Codex (GPT-6) and collaborating agents performed the research, derivation, writing and checks. [Licensing](LICENSE.md) covers the original text, results and code.
