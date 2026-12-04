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

These results concern symmetric error under a shared but unknown phase and ideal charge-conserving joint control. When $p=1/2$, the clock-free exponent is already unrestricted. Biases above one half follow by reversing the charge labels.

## Read and reproduce

| Question | Route |
| --- | --- |
| What is supplied and charged? | [Model](science/model.md) |
| How does the finite receiver work? | [Exact receiver and finite error](science/receiver.md) |
| What forces the superlinear threshold? | [Threshold theorem](science/threshold.md) |
| What happens at fixed span per copy? | [Linear-span frontier](science/frontier.md) and [Bellman formula](science/bellman.md) |
| Which ingredients are inherited? | [Related work](references/RELATED_WORK.md) |
| How can I reproduce the finite calculations? | [Verification](verification/README.md) |

The [learning route](learning/README.md) uses John Watrous's *The Theory of Quantum Information* for the background in state discrimination and fidelity. Start with the [source bridge](learning/WATROUS_BRIDGE.md), the [worked example](learning/WORKED_EXAMPLE.md), or the [30 milestones](learning/MILESTONES.md). [llms.txt](llms.txt) maps the mathematical reading routes.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
