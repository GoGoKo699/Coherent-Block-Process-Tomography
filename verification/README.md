# Reproducible finite checks

The tests in [`verify.py`](verify.py) exercise specific load-bearing identities and inequalities in the parallel-block proof, especially the tensor-factor ordering and transpose conventions. They use NumPy only.

From this directory:

```bash
python -m pip install -r requirements.txt
python verify.py
```

To regenerate [`results.json`](results.json) from the actual run:

```bash
python verify.py --write
```

The seed, runtime versions, tolerances and measured residuals are recorded in that file. Small differences in roundoff across numerical backends are expected. An assertion failure exits with an error.

## Scope of the checks

| Check | What is reproduced |
| --- | --- |
| Parallel tester and Fisher scores | Four choices of input dimension, output dimension, block length and joint input-state rank. A direct channel Kraus calculation on a purified input is compared with all tester probabilities. The normalization, effect completeness, and 320 score-coordinate/outcome central finite differences are checked. |
| Trace-preserving reduction | The explicit Kraus representation of the auxiliary map is trace preserving; its tensor-power action agrees with the mean tilted tester state. For every nonempty subset of the tested slots, reduction before and after the auxiliary map agrees. |
| Schur projectors and tails | Seven dimension/block-length pairs with blocks of at most four slots. Explicit permutation matrices and character projectors are used to test the projection identities, highest-weight eigenvalue, and all 21 subset-symmetrizer operator inequalities. The tail and one-outcome Schur bounds are also tested on the actual small tilted tester ensembles. |
| Covariance reshape | Four input/output dimension pairs. A symmetric finite random Hermitian ensemble checks the moment-to-map index contraction and both rectangular Gram covariances. The directional covariance along normalized input vectors and the corresponding closed-form expressions for the dominating CP map are compared directly. |
| Diamond bound | 192 sampled variational witnesses are bounded by the reshape norm; equality is checked for the identity Choi operator. |
| Query scaling | 6,282 dimension, block-length and accuracy cases check the arithmetic that reduces the robust-mean sample requirement to the claimed all-rectangular scaling, including dominance of the net-confidence term in the stated block regime. |

The tester tests use correlated inputs and a spectral-floor Choi state, not just independent Bell probes. The small Schur checks test the operator ordering itself, not only its expectation against a chosen input.

## Interpretation

The recorded run passed all assertions. The maximum matrix-identity residuals were at floating-point precision; the central score finite differences agreed to better than 2e-10. The smallest tested eigenvalues in PSD comparisons were consistent with zero up to roundoff.

These finite computations do **not** certify the universal asymptotic theorem, prove the large-block Schur tail, or evaluate the minimax statistical risk. The finite random Hermitian covariance checks test the index algebra of the CP-moment construction; they are not samples of the debiased Keyl estimator and do not independently establish the published moment theorem. Sampling diamond variational witnesses is not a diamond-norm optimization. The net-confidence check verifies the scaling arithmetic, not the robust-mean concentration theorem. Refer to the analytical proofs for those statements.

The resource being measured in the theorem is the number of channel calls; these tests do not benchmark a circuit implementation or total hardware memory.
