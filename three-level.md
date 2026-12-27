# Arbitrary changes among three consecutive levels

In [the diagonal rectangles](diagonal.md) at the free-fermion point keep the two lateral heights at zero. Suppose the bottom even heights belong to any three consecutive even levels containing zero, and similarly for the top. The triples can differ. The **centered** convergence of [the decomposition](split.md) holds with variance parameter $4/\pi$, without any frequency, spacing or condition-number assumption. As for [two levels](two-level.md), each such end gives a deterministic trace separately, even if the other end has arbitrary uniformly bounded admissible deterministic heights.

## 1. Squeezing the range

Translate heights so the three levels on the end under consideration are $0,2,4$. Its common lateral height $h$ can be any of these. In comparisons first use the one-ended laws with distant end flat at the respective lateral height. Subtract that height to use [the entrance formula](entrance.md) and add it back to the profile. For a sequence $P$ of such ends extract common subsequences of the two comparison signs, all necessary graph coefficients, and the three level densities $\rho_0,\rho_2,\rho_4$ as in [the flat-window theorem](flat-windows.md). Define two binary words on the interior by
$$
                  L_j=\min(v_j,2),\qquad B_j=\max(v_j-2,0).
$$
They satisfy $B\le L$. Take their corners and lateral heights zero to start with. Write $b,l$ for their deterministic traces given by [the two-level theorem](two-level.md). The same binary interior gives the same absolute trace with corners and lateral heights two, by §2 of that theorem. The strict comparison (Ferm28) in [strict.md](strict.md) gives
$$
                  b<l\quad\text{a.e. on }\{\rho_2>0\}
$$
since the density difference is precisely $\rho_2$.

For either sign the actual comparison profile $U$ is bracketed almost surely by
$$
                             l\le U\le 2+b
$$
using $L$ with sides zero and $2+B$ with sides four. The order follows by the nonnegative sine tests, as in [plateaux §1](plateaux.md). On $\{\rho_2>0\}$ this interval has diameter less than two. By [quantization](quantized.md), two independent profiles of the same sign thus agree there a.e., almost surely. On $\{\rho_2=0\}$ use (Flat1). Indeed every change has a site at level two among its endpoints, so the limiting change density is at most $2\rho_2$. The profile there equals the weak limit $2\rho_2+4\rho_4$ almost surely. This proves determinism for each sign, including when the extremes coexist at positive densities with almost no intermediate sites.

## 2. Matching the signs

Consider also the end with the first and last interior heights replaced by two and both corners at any one of the three levels, with lateral heights matching the corners. All are admissible. In §1 they have the same densities and the same $b,l$ almost everywhere. Indeed changing only the first and last interior bits in a binary word leaves the trace unchanged by [locality in strict §3](strict.md), comparing via the componentwise maximum if needed.

At the original corners the adjacent changes can be done one at a time by steps of two, maintaining admissibility. Each such change increases one pair count and decreases another. The same holds for raising both corners together by two while the two adjacent heights remain two. The column spaces at counts zero, one and two within a pair are nested. Consequently each operation changes just one column direction. For a fixed sign, apply the mixture consequence of [two-level §2](two-level.md) at each step. The two profiles involved agree modulo two almost everywhere. The global subtractions for the lateral heights change nothing modulo two. The strictly short interval in §1 is common to these profiles on $\{\rho_2>0\}$, and their prescribed values coincide on its complement. Hence every such step preserves the trace for this sign.

Finally the minus law with the modified adjacent heights and lateral height two dominates the plus law with the same modified interior and lateral height zero by conditioning next to the sides as in [two-level §2](two-level.md). It follows that the original minus trace dominates the original plus trace. The reverse order always holds, proving equality.

## 3. Returning to the physical rectangle

The equivalent opposite-end weighting in [entrance §3](entrance.md) leaves the deterministic trace unchanged. The stochastic squeeze, uniform integrability and separated-compact trace argument in [two-level §3](two-level.md) apply verbatim after undoing the global translation. Applying this independently at both ends and using the constant lateral walls gives the claimed centered result.
