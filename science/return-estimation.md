# Learning a return test with classical feedback

Let E be a memoryless channel on d levels. The target is the probability that one half of a maximally entangled pair returns to its Bell projector after two applications of E. With only one forward call per experiment and classical memory between experiments, additive error 0.1 at confidence two thirds costs $`o(d)`$ calls in the worst case.

This scalar admits a different adaptive strategy from full process tomography. A fixed nonadaptive block can estimate a crossed Choi contraction with order d calls. Here a transcript from a sequence of individual calls determines **which input** to test next.

## Which tester is allowed?

Choose a classical description of a Haar pure state $`\psi`$ on dimension $`D=dh`$, with a fresh h-level reference in each preparation. Set

```math
B=E\otimes\mathrm{id}_h,\quad \rho=B(\psi),\quad T=B^*(\psi).
```

The first experiments produce outcomes from $`\rho`$. A later input state Y chosen from these outcomes gives probability $`\mathrm{Tr}(TY)`$ on testing the output for $`\psi`$. The adjoint appears only in the calculation. Each experiment has the [one-call tester normalization](lower-bound.md) with its own conditional input. No Choi copy, output system or reference crosses an experiment boundary.

In the large-d and then large-h limit, $`\mathrm{Tr}(\rho T)`$ approaches the target by the Haar second moment and concentration. Also $`\mathrm{Tr}T`$ approaches one and its largest eigenvalue is at most the largest eigenvalue of $`\rho`$ up to vanishing error. Indeed the two Kraus Gram matrices have transposed means and expected squared Frobenius deviations bounded by $`1/h`$ and $`1/(D+1)`$. This last control matters for nonunital devices.

## Selecting rare columns

Fix a large integer k and use $`h=\lceil k^{1/4}\rceil`$. Draw D independent Gaussian matrices G with one or two columns each. For each of k settings u use the rank-one effects $`Guu^\dagger G^\dagger/(100D)`$ across all labels plus the remainder. Check validity first. With $`D^{1-1/(2k)}`$ samples per setting in mean, Poisson splitting gives order $`\sqrt D`$ labels seen in every setting at fixed k. Use a deterministic cap twice the mean rounded up and output a default estimate on failure.

The first qualifying G is asymptotically drawn with likelihood proportional to the product of all k directional intensities $`u^\dagger G^\dagger\rho G u`$. In the next experiments prepare the classical choice $`Y=GG^\dagger/\mathrm{Tr}(GG^\dagger)`$. With $`\lceil D/\sqrt k\rceil`$ calls the scaled frequency estimates $`\mathrm{Tr}(G^\dagger T G)/k`$ to vanishing error in the iterated limits. An unselected direction would usually have a return probability of order $`1/D`$. The likelihood tilt concentrates a useful squared component of order $`k/D`$ on the leading output directions.

## Why two columns?

One column isolates a leading eigenvector. Two columns with asymptotically Haar settings expose a leading plane. For the top two eigenvalues $`\lambda_1,\lambda_2`$, the limiting fractions y and $`1-y`$ of the selected weight maximize

```math
\int_0^1\log(\lambda_1 y s + \lambda_2(1-y)(1-s))\,ds
```

over $`1/2\le y\le1`$. A positive second eigenvalue makes the derivative at one negative infinite, forcing a second component. Counts of coincidences up to fixed orders estimate the needed eigenvalues via Gaussian moments. The one- and two-column readouts then determine the leading two contributions to $`\mathrm{Tr}(\rho T)`$ when the second eigenvalue is at least 0.15. At a tie the equal-weight readout already supplies their sum.

The uncaptured trace is at most $`\lambda_1(1-\lambda_1-\lambda_2)\le0.180625`$ up to vanishing error in that regime. A smaller second eigenvalue allows retaining only the first term, and a first eigenvalue below 0.18 allows retaining none. Adding 0.09 to the retained contribution suffices. For fixed k all selection batches are sublinear in d. The later calls cost a fraction of order $`h/\sqrt k`$ of d, tending to zero.

[Quantum Recurrence Query Depth](https://github.com/GoGoKo699/Quantum-Recurrence-Query-Depth) gives the full likelihood, concentration and degeneracy arguments and the comparison with ordinary random-basis collisions. The construction settles the failure of a linear lower bound at this tolerance. It does not give a matching lower bound or a computationally efficient implementation.

[Companion analysis in Quantum-Recurrence-Query-Depth](https://github.com/GoGoKo699/Quantum-Recurrence-Query-Depth/blob/9631f38f193042314eade36b9fee336bf44b5327/science/return-estimation.md). Compare the averaged one-call input and the backward effect from a Bell return. Bound the contribution of small eigenvalues.
