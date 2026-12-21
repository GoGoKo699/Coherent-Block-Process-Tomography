# Related work and scope

Literature checked 2026-12-21. This note identifies the closest known bounds and
the inherited ingredients of the proof. It is not a priority certificate.
Preprint versions are pinned below where verified; these results should also be
compared with subsequent revisions and publications.

Write $`a=d_{\mathrm{in}}`$, $`b=d_{\mathrm{out}}`$, and $`D=ab`$. The resource in this
work is **the number of channel invocations in a parallel quantum block**, with
arbitrary fresh reference systems, arbitrary joint inputs and measurements, and
classical adaptation between blocks. The block ends in a classical outcome.
It is not a bound on quantum register width, the number of measurement outcomes,
or the number of invocations in a causal/serial circuit.

## Comparison with established bounds

All asymptotic sample/query counts below suppress universal constants and fix
success probability at a constant greater than one half. The displayed
accuracy dependence concerns small positive error.

| Problem | Measurement/access model | Established query or copy scaling | Relevance |
| --- | --- | --- | --- |
| Arbitrary channels, diamond norm | Adaptive incoherent (one channel use per quantum block) | $`\Theta(D^3/\epsilon^2)`$ | Bravo-Prieto–Gong–Mele; our $`k=1`$ endpoint |
| Arbitrary channels, diamond norm | Unrestricted coherent access | $`\Theta(D^2/\epsilon^2)`$ | Mele–Bittel (upper); Chen–Girardi–Oufkir–Yu–Zhang (matching lower) |
| Arbitrary $`d`$-dimensional states, trace norm | At most $`k`$ copies per joint measurement | $`\Theta(\max\{d^3/(\sqrt{k}\epsilon^2),d^2/\epsilon^2\})`$ | Pelecanos–Spilecki–Wright (upper); Keskin–Luo–Majid–Radzihovsky (lower) |
| Arbitrary channels, diamond norm | Adaptive parallel blocks, $`1\le k\le b^2`$ | **$`\Theta(D^3/(\sqrt{k}\epsilon^2))`$** | This work |
| Rank-$`r`$ channels under Choi spectral promise, diamond norm | Adaptive incoherent | $`\Theta(abr^2/\epsilon^2)`$ | Chen–Oufkir; a different promise class |

In the state case $`a=1`$, the trace-norm result is inherited at the level of
scaling; the channel theorem is not a new state-tomography tradeoff. In the
square case $`a=b=d`$, the present theorem covers $`k\le d^2`$ and gives
$`\Theta(d^6/(\sqrt{k}\epsilon^2))`$. At $`k=d^2`$, it gives
$`\Theta(d^5/\epsilon^2)`$, still polynomially above the unrestricted coherent
$`\Theta(d^4/\epsilon^2)`$ complexity. The theorem is therefore a sharp
**partial** characterization of the coherence tradeoff, not the complete
interpolation between the extremes.

<a id="bravo2026"></a>
## Bravo-Prieto, Gong and Mele (2026): the two extremes

C. Bravo-Prieto, W. Gong, and A. A. Mele, [*Quantum memory advantage for
quantum process tomography*](https://arxiv.org/abs/2607.13476v2),
arXiv:2607.13476v2 (1 December 2026).
See [Theorem 1 and Section VI](https://arxiv.org/html/2607.13476v2).

Their one-query-block lower bound permits adaptive input/measurement choices
with fresh reference systems; their upper bound does not require ancillary
systems. At unrestricted dimension, their result establishes an incoherent
diamond-norm query complexity proportional to $`D^3/\epsilon^2`$, compared
with the fully coherent $`D^2/\epsilon^2`$ benchmark. They explicitly identify
intermediate coherent strategies and constrained quantum memory as unresolved
directions. Our lower bound departs from the one-query setting by controlling
the *correlated* input state of an arbitrary parallel $`t`$-slot tester; our
upper bound uses a specific allowed collective Choi-state measurement in each block.
The initial Choi normalization and ordinary one-slot tester formalism are not
new.

<a id="coherent2026"></a>
## Mele–Bittel and Chen–Girardi–Oufkir–Yu–Zhang (2026): unrestricted coherent complexity

A. A. Mele and L. Bittel, [*Optimal learning of quantum channels in diamond
distance*](https://doi.org/10.1038/s41567-026-03499-7), *Nature Physics*
(12 November 2026); [arXiv:2512.10214v3](https://arxiv.org/abs/2512.10214v3).
For Kraus rank at most $`r`$, the coherent upper bound is
$`O(abr/\epsilon^2)`$. Their dimensional lower bound is
$`\Omega(abr)`$ at constant error, and they separately establish an inverse-square
accuracy obstruction away from the minimal-rank regime. We do not infer a
joint dimension-and-accuracy lower bound by multiplying those separate results.

K. Chen, F. Girardi, A. Oufkir, N. Yu, and Z. Zhang,
[*Quantum channel tomography: optimal bounds and a Heisenberg-to-classical
phase transition*](https://arxiv.org/abs/2604.17369v2), arXiv:2604.17369v2
(9 July 2026). Their result supplies the matching simultaneous lower bound:
in the regime where the dilation ratio $`rb/a`$ is bounded away from one, the
complexity is $`\Theta(abr/\epsilon^2)`$ for either diamond distance or Choi
trace distance. Setting the rank cap to $`r=ab`$ gives $`rb/a=b^2\ge4`$, hence
$`\Theta(D^2/\epsilon^2)`$ for arbitrary channels with $`b\ge2`$.
This is the relevant unrestricted coherent baseline and remains a lower bound
for any restricted-block protocol. It does not by itself quantify the cost
of a finite parallel block cap.

<a id="stateblock2024"></a>
## Chen–Li–Liu (2024) and Keskin–Luo–Majid–Radzihovsky (2026): state-copy blocks

S. Chen, J. Li, and A. Liu, [*An optimal tradeoff between entanglement and
copy complexity for state tomography*](https://doi.org/10.1145/3618260.3649704),
STOC 2024, pp. 1331–1342; [arXiv:2402.16353v1](https://arxiv.org/abs/2402.16353v1).
They introduced the near-matching state-copy tradeoff with polylogarithmic
factors and accuracy conditions depending on block size.

U. Keskin, J. Luo, M. Majid, and M. Radzihovsky,
[*Tight Lower Bounds for State Tomography with Limited Entanglement*](https://arxiv.org/abs/2609.05718v1),
arXiv:2609.05718v1 (4 September 2026).
They establish the tight state-copy tradeoff without a block-size-dependent
small-error restriction. Their information-theoretic proof uses a Schur
symmetry argument, notably the trace Fisher-information estimate of
Theorem 8.1.
The source's indexed theorem was checked together with its abstract; direct
full-text rendering was unavailable in this literature check.

**Why the state-copy lower bound alone is insufficient.** A general parallel
$`t`$-use channel experiment has tester effects satisfying
```math
  p_J(y)=a^t\mathrm{Tr}(T_y J^{\otimes t}),\qquad
  \sum_y T_y=\tau^T\otimes I_{B^{\otimes t}},
```
where $`\tau`$ can be entangled across the $`t`$ input ports. This is not in
general a state-copy POVM: its normalization need not be proportional to the
identity. The ensemble mean after tilting by the Choi state is
```math
  \mathcal R_J^{\otimes t}(\tau^T),\qquad
  \mathcal R_J(X)=a\sqrt{J}(X\otimes I_B)\sqrt{J},
```
rather than $`J^{\otimes t}`$. Replacing the arbitrary tester by independent
Choi-copy measurements would therefore not justify the desired operational
lower bound. The new use of the exact trace-preserving Choi constraint makes
$`\mathcal R_J`$ trace preserving, so that subset marginals retain the tensor
channel form. A uniform subset-symmetrizer tail then controls the Schur row
length at $`O(\sqrt t+t/b)`$ for *any* input $`\tau`$, without requiring a small
product of accuracy and block length. A compact tangent prior and a
van Trees argument turn this bound into a minimax statement, rather than
assuming that the estimator is unbiased or that successful local estimation
is equivalent to a global risk estimate.

<a id="keyl2025"></a>
## Pelecanos–Spilecki–Wright (2025): the debiased Keyl estimator

A. Pelecanos, J. Spilecki, and J. Wright, [*The debiased Keyl’s algorithm:
a new unbiased estimator for full state tomography*](https://arxiv.org/abs/2510.07788v1),
arXiv:2510.07788v1 (9 October 2025).
The [full text](https://arxiv.org/html/2510.07788v1) gives the estimator and
its unbiasedness and exact second moment (Theorems 1.3–1.4), bounds the first
two moments of the Schur diagram's height (Lemma 6.2, in particular
$`\mathbb E\ell(\lambda)\le2\sqrt k`$), and obtains the log-free state-copy upper
bound (Theorem 6.1).

Our measurement primitive, unbiasedness, and second-moment identity are
inherited. The channel-specific part is to use that second moment in
positive-semidefinite covariance order after a rectangular reshaping, to
control the diamond norm through a partial trace of the squared Choi error.
A Frobenius-to-Choi-trace estimate followed by a dimension-dependent
Choi-to-diamond conversion would not yield this rate for arbitrary rectangular
channels. The robust directional estimates below avoid the logarithmic
loss of a direct matrix concentration approach.

<a id="lugosi2019"></a>
## Lugosi–Mendelson (2019): robust Euclidean means

G. Lugosi and S. Mendelson, [*Sub-Gaussian estimators of the mean of a random
vector*](https://doi.org/10.1214/17-AOS1639), *Annals of Statistics* **47**(2),
783–794 (2019); [arXiv:1702.00482](https://arxiv.org/abs/1702.00482).
Theorem 1 gives a high-confidence Euclidean mean estimate for i.i.d. vectors
having only finite covariance, with error bounded by a universal constant
times
```math
  \sqrt{\mathrm{Tr}(\Sigma)/m}
  +\sqrt{\|\Sigma\|_{\infty}\log(1/\delta)/m},
```
where $`m`$ is sample size and $`\delta`$ the failure probability (with enough
samples for the prescribed confidence).

The use here is classical post-processing, not an additional quantum
measurement primitive. Apply the mean estimator to the realification of the
reshaped Keyl sample acting on each member of a fixed quarter-net of the
complex input sphere. Its covariance trace is $`O(Db/k^{3/2})`$ and its operator
norm is $`O(1/k)`$ for $`k\le b^2`$. All directions reuse the same independent
Keyl samples; a confidence union bound over the net, whose logarithmic
cardinality is $`O(a)`$, does not multiply channel queries. These estimates can
then be fitted by a physical Choi operator in the induced directional norm.
This is the ingredient that removes the earlier multiplicative logarithm and
gives the exact upper scaling, including for rectangular dimensions. We do
not claim efficient implementation of the robust means, net enumeration, or
the subsequent fit.

<a id="chenoufkir2026"></a>
## Chen–Oufkir (2026): incoherent low-rank channels

K. Chen and A. Oufkir,
[*Near-optimal incoherent tomography of low-rank quantum channels*](https://arxiv.org/abs/2609.23752v1),
arXiv:2609.23752v1 (20 September 2026).
They prove a tight $`\Theta(abr^2/\epsilon^2)`$ incoherent bound when
the nonzero eigenvalues of the *unnormalized* Choi operator have a lower bound
of order $`a/r`$ (equivalently order $`1/r`$ for the normalized Choi state), and an
upper bound up to an input-dimensional logarithm for general low-rank
channels. The indexed abstract and theorem descriptions were checked; direct
full-text rendering was unavailable in this literature check.

This is an important result for a different resource and promise class.
Neither their rank-dependent result nor the full-rank $`k=1`$ endpoint should
be advertised as an advance of the present work. We take no low-rank promise
and do not derive a rank-dependent coherent-block tradeoff.

## Other standard tools and neighboring problems

- J. Watrous, [*Simpler semidefinite programs for completely bounded
  norms*](https://arxiv.org/abs/1207.5726) (2013), supplies the standard
  completely bounded norm formalism.
- R. D. Gill and B. Y. Levit, [*Applications of the van Trees inequality:
  A Bayesian Cramér–Rao bound*](https://doi.org/10.2307/3318681), *Bernoulli*
  **1**, 59–79 (1995), provide the classical Bayesian information inequality
  underlying the minimax conversion.
- G. Chiribella, G. M. D’Ariano, and P. Perinotti,
  [*Theoretical framework for quantum networks*](https://doi.org/10.1103/PhysRevA.80.022339),
  *Physical Review A* **80**, 022339 (2009), describe the more general
  causal quantum comb formalism. The parallel tester normalization above is
  not an arbitrary comb normalization.
- S. Chen and W. Gong, [*Efficient Pauli Channel Estimation with Logarithmic
  Quantum Memory*](https://doi.org/10.1103/PRXQuantum.6.020323),
  *PRX Quantum* **6**, 020323 (2025), study structured Pauli channels and a
  different quantum-memory resource, not minimax diamond-distance tomography
  of arbitrary channels with a parallel block cap.

## Remaining questions

The present proof does not resolve the optimal general-channel interpolation
for $`k>b^2`$. The lower bound in that regime degrades to order
$`D^3/[\epsilon^2(\sqrt{k}+k/b)]`$, supplemented by the unrestricted coherent
lower bound; equality is not claimed there. Nor does the lower bound apply
to coherent serial strategies with causal quantum feedback between
invocations inside a block. A bound on the number of simultaneous invocations
is not a bound on memory width throughout a circuit. Efficient implementation
of the block POVM or the classical reconstruction, a rank-sensitive block
tradeoff, and constants and optimal boundary regimes remain open directions.
