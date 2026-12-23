# Reproduce the verification

Run from the repository root using Python 3.12.

```sh
python -m pip install -r verification/requirements.txt
OPENBLAS_NUM_THREADS=1 python verification/verify.py --output verification/results.json
OPENBLAS_NUM_THREADS=1 python verification/verify_clock_leakage.py --output verification/leakage_results.json
OPENBLAS_NUM_THREADS=1 python verification/verify_mean_energy.py --output verification/mean_energy_results.json
OPENBLAS_NUM_THREADS=1 python verification/verify_phase_alignment.py --output verification/phase_alignment_results.json
```

The scripts exit with an error if a check fails. Without `--output`, each prints its JSON report. The seed, numerical results and package versions of the original checks are recorded in [results.json](results.json); the additional checks have separate [mean energy](mean_energy_results.json), [leakage](leakage_results.json) and [relative-phase alignment](phase_alignment_results.json) reports. All scores are probabilities or rates per input signal using natural logarithms.

## Finite receivers

For 360 cases the script builds the two invariant density matrices in the binary word and clock charge basis. It diagonalizes their difference and compares the equal-prior error to the charge-sector secular formula. The largest residual was $4.86\times10^{-16}$. The same cases test the upper and lower bounds from the zero-rejection sector projector, including sparse clock profiles and both signs of the bias.

The script checks 60 product-clock examples by convolving the two independent charge distributions and comparing the joint projector with separate block acceptance. It also compares the single-copy sine weights with the top eigenvector of the path matrix. The 52 finite sine errors agree with the closed form to $1.67\times10^{-16}$. The script checks the exact no-clock projection formula separately.

## Rate frontier

The numerical Bellman operator uses a common lattice for the clock position and both binomial types. It masks transitions that leave the clock interval, takes the inner minimum over the feasible type and then the outer maximum. The reported residual is the infinity norm of one further application of the operator. The contraction controls iteration error on that lattice.

For three finite instances, the script checks the method-of-types envelope for 18 strictly positive profiles. It also uses SLSQP with an analytic gradient for five finite quadratic-over-linear instances. Each SLSQP run starts from the associated Bellman-rate profile. Its reported score is a feasible finite-block score obtained by direct evaluation after optimization.

The table shows Bellman grid estimates $`C_\infty-\min r`$ for $`p=1/4`$, where $`C_\infty=-\log(5/8)\approx0.470004`$. The signal bias and tilted bias both lie on all three grids used here.

| Span per signal | Grid spacing 1/20 | Grid spacing 1/40 | Grid spacing 1/80 |
| --- | ---: | ---: | ---: |
| 0.25 | 0.431158 | 0.430670 | 0.431352 |
| 0.50 | 0.458542 | 0.458570 | 0.458525 |
| 1.00 | 0.468891 | 0.468877 | 0.468889 |
| 1.50 | 0.469892 | 0.469893 | 0.469892 |
| 2.00 | 0.469992 | 0.469992 | 0.469993 |

The large-span examples in the JSON show deficits of about $1.13\times10^{-3}$, $1.12\times10^{-5}$, $1.08\times10^{-7}$, and $1.07\times10^{-9}$ at integer ratios 1 through 4 on the grid of spacing 1/40. The corresponding unit-span decreases in log deficit range from 4.607 to 4.642, near the analytic large-span slope 4.621. The iteration residual bounds the accuracy of each discrete fixed point. The continuum limit has a separate analytic justification.


## Charge-leakage frontier

The additional verifier reconstructs the sector collision expression in the log domain without materializing the full signal Hilbert space. It checks the dominant-charge converse on 55 seeded random profiles, tests the collision formula and fidelity sandwich against direct sector Helstrom diagonalization in 20 small cases, and verifies the piecewise expression for the limiting rate by scalar minimization. The large-batch calculation compares finite projection rates and analytically predicted limits at several leakage rates and batch sizes. All finite Gaussian-tail examples satisfy the two finite projection bounds.

For the signal bias fixed at 1/4, the following representative projection rates use 384 signals and a span of 30100 charge units. At zero limiting leakage rate the allowance is $`\epsilon_n=e^{-\sqrt n}`$; otherwise it is $`\epsilon_n=e^{-\gamma n}/4`$.

| Limiting leakage rate | Finite projection rate | Predicted limiting rate |
| ---: | ---: | ---: |
| 0 | 0.403638 | 0.470004 |
| 0.04 | 0.410710 | 0.430004 |
| 0.15 | 0.330542 | 0.339163 |
| 0.35 | 0.286626 | 0.287682 |

The finite projection rate is $`-\log E(w)/n`$, not an exact finite optimum Bayes exponent. At zero limiting rate the allowance is relatively smaller at this finite batch size than the allowance for leakage rate 0.04, so the order of those two finite entries need not match the limiting order. The [leakage theorem](../science/clock_leakage.md) proves the rate by combining its uniform converse with the coherent Gaussian-tail construction; numerical convergence is supporting evidence, not an extrapolation used to prove it. All probabilities count every run.


## Relative-phase alignment

The phase-alignment verifier constructs the Gaussian phase-mixture density matrix in the symmetric Dicke basis. It checks positive rank-one domination and the finite witness lower bound against exact finite Helstrom discrimination in 552 cases. It independently builds the full binary-word charge-sector matrices in 48 cases, comparing their optimal error with the symmetric-block reduction (largest absolute residual below $`2\times10^{-16}`$). It checks both multiplicative projector inequalities in 630 finite sectors using explicitly rotated Dicke subspaces and Gaussian clock weights, and verifies the one-copy mismatch formula. All probabilities count every trial. Floating-point residuals of the positive-operator and projector checks are below the numerical tolerance.

At bias 1/4 the clock-free and aligned ideal rates are about 0.287682 and 0.470004. The critical inverse-batch-size variance parameter $`\lambda=n\sigma_n^2`$ gives the following representative **upper bounds on the optimum rate**, from the $`t=p_2`$ witness. They are not estimates of the exact critical-rate function.

| Critical variance parameter | Asymptotic converse bound | Finite witness bound at 2048 signals |
| ---: | ---: | ---: |
| 0.01 | 0.469779 | 0.470456 |
| 0.10 | 0.467835 | 0.468510 |
| 1 | 0.453472 | 0.454141 |
| 10 | 0.417602 | 0.418306 |

The finite witness bound can exceed the limiting perfectly aligned rate because finite constant factors contribute to the negative logarithm per signal. The [alignment theorem](../science/phase_alignment.md) proves the strict deficit for every positive limiting critical variance, the clock-free collapse for larger variance, and the attaining finite-span construction when the variance is smaller than inverse batch size. The numerical calculations check the finite formulas rather than determining the exact critical exponent.

## Mean energy

The [mean-energy verifier](verify_mean_energy.py) compares explicit word-sector matrices against a log-domain binomial calculation in 64 cases. It checks the moment converse below half bias and the sector eigenvalue bounds on both sides. Twelve comparisons between the [scalar formula](../science/mean_energy.md#a-scalar-formula) and the original Bellman grid at spacing 0.01 differ by less than 0.00025. This includes lattice error. For bias 3/4 the script separately sums the geometric tail beyond sector $`n`$ by a geometric series and checks the finite upper bound.

The [report](mean_energy_results.json) also brackets the optimal receiver's error **for each constructed clock**, using the maximum conditional word probability for the lower bound and projection for the upper bound. At bias 1/4 and 16,384 signals, dividing by $`(3/4)^n n^{-\lfloor E\rfloor/2}`$ gives the following numerical intervals, rounded outward.

| Mean cap | Lower | Upper | Limiting coefficient |
| ---: | ---: | ---: | ---: |
| 0.5 | 0.37505 | 0.37507 | 0.37500 |
| 1 | 3.07791 | 3.08884 | 3.18198 |
| 2.5 | 4.77111 | 4.77130 | 4.77297 |

The finite checks use floating-point arithmetic. Optimality across arbitrary clock states and convergence to the displayed coefficients follow from the [fixed-budget proof](../science/fixed_mean.md).
