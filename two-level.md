# Arbitrary binary diagonal data

Consider the [diagonal rectangles](diagonal.md) at the free-fermion point. If the lateral walls have height zero, and each end independently takes its heights in $\{0,2\}$ or in $\{-2,0\}$, the **centered** convergence of [the decomposition](split.md) to the Dirichlet GFF holds, with variance parameter $4/\pi$. No assumptions on periods, runs, local frequencies or singular values are needed. All profiles are deterministic and can depend on the mesh. As usual the same result holds after global translation in height.

We prove the stronger one-end assertion. A bottom of the indicated form gives a deterministic trace along each subsequence with convergent graph entries and a field limit, even with arbitrary uniformly bounded data on the top. No condition on the top is needed for this assertion beyond that bound and admissibility. The trace is generally not given by the weak limit of the heights themselves.

## 1. Strictness on mixed regions

By height reflection assume the bottom has values in $\{0,2\}$. Use the subsequences, notation and density $\rho$ of [the plateau estimate](plateaux.md). We claim for either comparison sign
$$
          0<U(x)<2\quad\text{for a.e. }x\text{ with }0<\rho(x)<1,
                         \quad\text{almost surely}.             \tag{Ferm20}
$$

Here is a useful test profile. Keep only a subset $I$ of the sites with $v_j=2$, with mutual spacing at least $d$ and distances at least $d$ from the corners, for sufficiently large fixed $d$. Put zero elsewhere. Pass to further subsequences as needed and write
$$
             n^{-1}\sum_{j\in I}\delta_{j/n}\longrightarrow
                                  \sigma(x)\,dx .
$$
Its entrance law is deterministic and agrees for the two signs. Indeed the graph bound follows from [six §3](six.md). With a flat opposite end the [uniform criterion](criterion.md) and [currents §§2–3](currents.md) give vanishing variance in the iterated row limits and equal means, for every sine test. Thus the bridge traces in [entrance §3](entrance.md) are deterministic with the same values. For this inference one may use the lower bound on second moments under weak convergence after subtracting the limiting mean. The entrance laws without the opposite end have the same property by equivalence. Write $u_I$ for the resulting profile, suppressing the subsequence choice.

The computation in [pulse §§2–3](pulse.md) gives, with a uniform error constant,
$$
      \int_0^1 u_I(x)\sin(\pi x)\,dx
       =\frac{2w_*}{\pi C}\int_0^1 \sigma(x)\sin(\pi x)\,dx
                              +O(\log d/d^2).                   \tag{Ferm21}
$$
In detail use the plus sign. The diagonal update entries $R_{jj}$ converge to the positive constant $C$ away from the corners and are bounded away from zero. The bound (D8) applies to any such subset, by the pair spacing and the distance from the reflected groups. For clarity, in this flat application one can use **one pair per cell** for every $n$, including odd $n$. On the antiperiodic extension of length $2W$ the $2n$ cell frequencies are twice the leading angles $\omega\in(-\pi/2,\pi/2)$, with $\omega$ an odd multiple of $\pi/(2W)$. The flat operator $H$ on an input sum-column sequence is the identity. On difference columns it is the multiplier given by the quotient of their leading evaluations by those of the sums, with the same cell phase. These evaluations are proportional to $i B(\omega)$ and $A(\omega)$ by [pulse §1](pulse.md) on replacing cosine by an exponential and using the corresponding row convention. Thus the quotient is bounded and piecewise smooth with bounded derivative, since $A$ stays positive. The reflected sector gives the original $H$. This is precisely the multiplier hypothesis in [defect §2](defect.md), with groups consisting of a pulse pair and its successor or their reflected images. The constant in (D8) is uniform. Thus the inverse differs from the inverse diagonal by $O(\log d/d)$ in norm. The two test vectors have norms $O(d^{-1/2})$ and entrywise products $(4w_*/W)\sin(\pi j/n)+O(W^{-2})$. The resulting leading sum is integrated against $\sigma$ instead of the equally spaced counting measure, with the factor $1/\pi$ from (D13). This proves (Ferm21).

Fix one comparison sign. Let $B$ be the set of $x$ with $\rho(x)>0$ at which the marginal assigns positive probability to zero. Use measurable representatives, for example limits of local averages where they exist. Suppose $B$ has positive measure. We can retain a deterministic subset of pulse sites of limiting normalized measure $\mathbf1_B\rho\,dx$. Indeed approximate $B$ in Lebesgue measure by finite unions of intervals, use the weak convergence for each such union, and take a diagonal sequence on a countable dense set of continuous tests. Discard the bounded corner regions of width $d$. Split the retained sites by their residue modulo $d$. For each $n$ choose a residue maximizing the sum of $\sin(\pi j/n)$. After extraction the associated $\sigma$ satisfies
$$
       0\le \sigma\le {\bf1}_B\rho,\qquad
       \int_0^1 \sigma(x)\sin(\pi x)\,dx\ \ge\
                         \frac1d \int_B\rho(x)\sin(\pi x)\,dx .
$$
For sufficiently large fixed $d$, (Ferm21) is therefore positive. By (Ferm16), $u_I$ vanishes outside $B$ almost everywhere. But stochastic order gives $U\ge u_I\ge0$ almost surely as profiles by the first paragraph of [plateaux](plateaux.md) after (Ferm16). This forces $u_I=0$ almost everywhere on $B$ as well, a contradiction. It follows that $U>0$ almost everywhere on $\{\rho>0\}$ almost surely.

For the other inequality use a wall at two except for a sparse subset of the zeros. Take the lateral and distant walls at two. This profile dominates the given one with distant zero end, for the same sign. Its deficit from two is exactly the preceding sparse profile for the opposite sign, by height reflection about one. Repeating the argument with $1-\rho$ and $2-U$ gives strictness below two on $\{\rho<1\}$, proving (Ferm20). All comparisons in this paragraph use admissible corners. In particular the first interior even site can have either zero or two at either corner value.

## 2. Changing the lateral height

By (Ferm16), (Ferm20) and [quantization (Ferm13)](quantized.md), each sign has a deterministic entrance profile. Indeed two independent copies agree on the pure sets and differ by less than two on the mixed set, so they agree almost everywhere almost surely. This forces a point mass by testing against a countable separating family. Write the two results as $u_+,u_-$. They satisfy $u_-\le u_+$ by the side comparison in [diagonal §1](diagonal.md).

We need the following consequence of (Ferm13). Two end matrices at the same width, with $n-1$ independent columns in common after changes of basis, give profiles with the **same phase** almost everywhere in any joint subsequential limit for the same sign. More precisely the two independent entrance profiles differ by an even integer a.e., almost surely. Indeed normalize both exterior vectors by their leading component in the spectral basis and take the average of these normalized vectors. The result is decomposable since it is an exterior product of the common columns with a linear combination of the respective last columns, and still has leading component one. Its signed minors converge coefficientwise. Its limiting series in (Ferm12) is the arithmetic mean by linearity, thus is given by the equally weighted mixture of the two entrance laws. The proof of (Ferm13) uses only decomposability before passage to the limit, coefficientwise convergence and (Ferm12) with bounded profiles. Consequently it applies to this mixture, proving the consequence. It is not necessary to realize the average vector by a new physical end.

Keep the interior even heights of the bottom unchanged but raise both lateral walls and the two bottom corners to two. Use a flat level-two distant end and sign minus. Denote the resulting deterministic bottom trace by $u'_-$. Indeed after subtracting two this is the already treated case with heights in $\{-2,0\}$ by reflection. Its density of twos before subtraction agrees with $\rho$ in the interior. In particular it agrees with $u_-$ on the pure sets and is strictly between zero and two on the mixed set.

Raising the corners as described reduces the first pair count by one and increases the last by one. For each pair the column spaces of counts zero, one and two are nested. Thus the two end matrices have $n-1$ common dimensions, even though the single column at count one is a sum. Subtracting two globally does not change any pair count. The preceding consequence, applied to sign minus, gives $u'_- - 2\equiv u_-\pmod 2$ a.e. Strictness and the pure-set values show $u'_-=u_-$.

Finally the minus law with raised sides dominates the plus law with original sides. To see it, condition in each on all first and last interior odd sites along the sides. The conditioned heights are at least one with the raised sides and at most one with the original sides. All side factors are now constant. The remaining fields are ordered by ordinary boundary monotonicity since the bottom interior data are unchanged, and the distant end was also raised. This works for every pair of conditioning values of positive probability. Hence
$$
                         u_-\le u_+\le u'_-=u_-.
$$
This proves equality of the deterministic comparison traces.

## 3. The physical law

For an arbitrary uniformly bounded opposite end, [entrance §3](entrance.md) keeps the common deterministic bottom trace in both comparison laws. At any positive macroscopic distance from the bottom the sine averages converge in law by (Ferm10)–(Ferm11). Letting that distance tend to zero gives the common deterministic sine integrals. The original law lies between the two laws, so this conclusion holds for every nonnegative sine polynomial by stochastic ordering, with convergence in probability to its limiting constant in the iterated limit. It then holds for all sine polynomials by taking differences.

In particular the first sine average in the original law has second moment about its limiting constant tending to zero in the iterated limit. Indeed it is tight there, and (S4) in [the decomposition](split.md) applies at every mesh, since the total absolute mass in this average is at most one. The resulting uniform exponential tails upgrade convergence in probability to convergence in second moment. Explicitly, for all sufficiently small fixed positive limiting row heights and sufficiently large widths depending on the height, the two tails at a common fixed threshold have probabilities below $1/4$. The iteration after (S4) now has uniform constants. The same argument applies to the other sine averages.

The [trace argument in ends §3](ends.md) now applies exactly as in [diagonal-modes §4](diagonal-modes.md). The uniform off-diagonal limits (S2) identify the means, with end intervals discarded by the uniform mean bound. In the first sine variance one can discard pairs outside separated compact sets by positive association. The resulting lower bound and vanishing variance force the first sine integral of the harmonic trace to have variance zero, and nonnegative covariances give the same conclusion for all the sine tests. Thus the trace is deterministic. Apply the same proof at the top after time reversal, and use [the constant arc comparison](arcs.md) on the two lateral sides. For the stated two-end hypothesis the harmonic shift in [the decomposition](split.md) is consequently deterministic along every extracted subsequence, so centering gives the asserted convergence.
