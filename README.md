# Finite Clock Coherence Testing

**How large must a quantum clock be to recover the full error exponent of a coherence test?** For a biased signal, the clock's charge span must grow faster than the number of signal copies. Even a clock with an arbitrarily large fixed span per copy leaves a strictly smaller exponent.

The receiver distinguishes a phase-aligned pure qubit state from its independently dephased version. It gets one disposable clock aligned with the source and can make an arbitrary joint measurement that conserves total charge. Every trial receives a binary answer. The two hypotheses have identical charge populations.

## Charge span and reliability

Let $n$ be the number of signal copies, $L$ the allowed clock charge span in signal-gap units, and $p$ the excited-state population. For fixed $0\lt p\lt 1/2$, the unrestricted rate is

```math
C_\infty=-\log\big((1-p)^2+p^2\big).
```

| Clock span | Optimal symmetric error exponent |
| --- | --- |
| Sublinear in the copy count | Unassisted rate, $-\log(1-p)$ |
| A fixed positive span per copy | Strictly between the unassisted and unrestricted rates |
| Superlinear in the copy count | Unrestricted rate, $C_\infty$ |

The [charge-sector receiver](science/receiver.md) projects onto the conditional coherent state in each total-charge sector. It never rejects a coherent input and achieves the optimal symmetric error exponent. A [fixed-point formula](science/bellman.md) determines the exponent at every finite span per copy. After the large-batch limit, the span per copy needed for a small deficit grows logarithmically in the inverse deficit. The sharp logarithmic decay rate in that ratio is $\log(2)/(p-p_2)$, with $p_2=p^2/((1-p)^2+p^2)$.

## Mean energy depends on which level is favored

A clock can have a wide span and still have very little energy above its ground. The [mean-energy theorem](science/mean_energy.md) puts the ground at zero, charges the initial mean in signal gaps and removes the span cap. The answer depends on the direction of the signal bias.

| Excited population | Mean energy needed for the ideal exponent |
| --- | --- |
| Below one half | The mean budget per signal must diverge. At any finite ratio the entire rate curve agrees with the span curve. |
| Above one half | Even a budget tending to zero subexponentially suffices. Exponential decay along any subsequence rules out the full rate. |
| One half | No clock is needed. |

Below one half, a [fixed mean budget](science/fixed_mean.md) of $`E`$ gaps changes the optimal error by a factor of order $`n^{-\lfloor E\rfloor/2}`$ relative to a clock at its ground. The coefficient varies between integer thresholds. At most three occupied charges suffice to attain the sharp asymptotic coefficient.

## Charge leakage is a different resource

A clock that is almost a charge eigenstate can still attain the full error exponent, provided its small coherent tail has sufficiently large charge span. If one charge has probability at least $`1-\epsilon_n`$, the leakage allowance decays at rate $`\gamma=\lim -\log(\epsilon_n)/n`$, and the span is superlinear, the exact optimal exponent is

```math
C_\gamma=\min_{0\le x\le1}
\bigl[-x\log p-(1-x)\log(1-p)+(D(x\|p)-\gamma)_+\bigr].
```

The [charge-leakage frontier](science/clock_leakage.md) gives its three explicit regions and a pure-clock construction. With $`\epsilon_n=e^{-\sqrt n}`$, the full exponent is recovered while the clock's phase Fisher information and relative entropy of asymmetry vanish. This construction still needs a superlinear occupied charge span and precise coherent amplitudes. Its dominant charge can sit far above the ground.

## Relative-phase accuracy is a second threshold

Suppose a hidden Gaussian phase offset of variance $`\sigma_n^2`$ is shared by the entire coherent signal batch relative to the supplied clock. For fixed biased signals the [alignment theorem](science/phase_alignment.md) gives the sharp criterion for recovering the perfectly aligned unrestricted exponent:

```math
L_n/n\to\infty,\qquad n\sigma_n^2\to0.
```

If $`n\sigma_n^2\to\infty`$, the error exponent is the clock-free rate $`-\log(1-p)`$ regardless of the clock's span. Every positive finite limiting value of $`n\sigma_n^2`$ causes a strict deficit even with an ideal phase reference. A charge-sector receiver with a wider accepting subspace tolerates the vanishing relative mismatch and attains the ideal exponent on the fast-alignment side. The exact critical-rate function remains outside this theorem. There is no additional charge-leakage constraint in this alignment analysis.

All results concern symmetric error, mandatory decisions and ideal charge-conserving joint control. The span, mean and leakage results assume exact relative alignment. Reversing both charge labels preserves a span cap but can change the mean above the ground.

## Read and reproduce

| Question | Route |
| --- | --- |
| What is supplied and charged? | [Model](science/model.md) |
| How does the finite receiver work? | [Exact receiver and finite error](science/receiver.md) |
| What forces the superlinear threshold? | [Threshold theorem](science/threshold.md) |
| What happens at fixed span per copy? | [Linear-span frontier](science/frontier.md) and [Bellman formula](science/bellman.md) |
| What does energy above the ground buy? | [Mean-energy law and scalar rate formula](science/mean_energy.md) and [exact fixed-budget asymptotics](science/fixed_mean.md) |
| Can almost all clock weight occupy one charge? | [Charge-leakage reliability frontier](science/clock_leakage.md) |
| How accurately must the clock be aligned? | [Relative-phase alignment threshold](science/phase_alignment.md) |
| Which ingredients are inherited? | [Related work](references/RELATED_WORK.md) |
| How can I reproduce the finite calculations? | [Verification](verification/README.md) |

The [learning route](learning/README.md) uses John Watrous's *The Theory of Quantum Information* for the background in state discrimination and fidelity. Start with the [source bridge](learning/WATROUS_BRIDGE.md), the [worked example](learning/WORKED_EXAMPLE.md), or the [30 milestones](learning/MILESTONES.md). [llms.txt](llms.txt) maps the mathematical reading routes.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
