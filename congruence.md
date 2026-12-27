# Locating the possible trace values

In the second line of [(Wall8)](displaced.md) one can in fact conclude for each listed member $i$ that
$$
                     U_i(x)-a(x)\in\mathbb Z\quad
                   \text{almost surely for a.e. }x               \tag{Wall13}
$$
on the interval of agreement. In particular two independent copies have traces agreeing modulo one. Here we retain an exterior test of the **first** sample through the crossing and the sign argument. All section numbers below refer to [the displaced pair](displaced.md).

Take simultaneous good points where also every $U_i$ almost surely has a Lebesgue point, by Fubini. Suppose for some $k\ge0$ that $U_1=U_i$ has positive probability in a compact interval strictly between $a(x)+k$ and $a(x)+k+1$. Choose a slightly enlarged interval $(u,v)$ still strictly inside this gap, with endpoints of zero probability. With an independent second sample from the list sufficiently close in essential infimum to $a(x)$, there is then positive probability for
$$
                   u<U_1(x)<v,\qquad
                   U_1(x)-U_2(x)>k+2\theta
$$
with some positive continuity threshold $\theta$ for $(U_1(x)-U_2(x)-k)/2$.

Let $E$ denote only the event that the distant test of $h_1$ belongs to $(u,v)$. In §3 use the joint exterior condition $E\cap\{\text{distant difference test}>\theta\}$. Place both distant tests in the same patch, far beyond the two strips and the half-disk used to condition for the cap. The joint exterior event has limiting probability bounded below independently of $\epsilon$. The conditional variance estimate and the product estimate there apply unchanged. Consequently the red crossing has probability bounded below jointly with $E$, dropping the condition on the difference. Use §4 with $d=1$, retaining the first sample in the coupling. Denote the weak crossing by $P$. For some $p_0>0$ we have $\mathbb P(E\cap P)\ge p_0$. This lower bound does not require the low exterior parameter $H$ to have been chosen yet. Every sufficiently large fixed $H$ permits exactly the same monotone transfer.

The two contacts of (Rch3) may be required with arbitrarily small unconditional failure probability by choosing $H$ and then the test windows appropriately, as in its proof. Take their combined failure probability below $p_0/8$. Now condition on the exterior heights of $h_1$ alone, outside a large half-disk with the distant test still farther out. This conditioning records $E$. For the finitely many remaining bulk attachments of §5, the conditional probability of their conjunction is bounded away from zero in probability by (B1). Indeed there are fixed compact buffers in both systems disjoint from the exterior data, so the flower proof and conditional association apply also with the second sample unconditioned. Take $\beta>0$ so that the probability of this conditional probability being below $\beta$ is less than $p_0/4$. The conditional probability of simultaneous shoulder contacts is at least $1/2$ except on a set of probability below $p_0/4$. Given the exterior heights the weak crossing, simultaneous contacts and bulk attachments are positively associated. Integrating their conditional lower bound, now with the exterior indicator, gives probability at least $\beta p_0/4$ of the shielding walk jointly with $E$.

For the conditional signs, fix in addition the individual heights on the support of the distant test. Any further pinned components then contain a vertex strictly outside the walk. Thus the same no-negative-pin argument gives (Wall12) **jointly with $E$**, with a possibly smaller uniform positive constant. In particular no association of the two-sided event $E$ with the other tests is assumed.

But the central test of $h_1$ and its distant test differ by $o(1)$ in probability in the iterated limits. Both have vanishing Gaussian contributions and both harmonic tests tend to $U_1(x)$ by the argument of §6 applied to the almost sure Lebesgue point. For the distant test take its height to zero in the order of §3, or diagonalize it sufficiently slowly. In either case the Poisson convolutions of its fixed horizontal density are uniformly bounded, and the same is true of the central test as $\epsilon\downarrow0$. At each choice of fixed scales the mesh limit can be used for the two tests jointly, making all these errors arbitrarily small in the successive choices. The closed inequality for the distant test on $E$ is at most $v$, while the lower bound on the test of $g$ is $a(x)+k+1-o(1)>v$. This is incompatible with the joint lower bound and proves (Wall13).
