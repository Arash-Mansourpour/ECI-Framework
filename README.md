# ECI Framework

<div align="center">

**Evolutionary Cognitive Intelligence**

Evidence-gated multi-agent systems · Persian NLP · Applied AI engineering

**Author:** Arash Mansourpour

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Status](https://img.shields.io/badge/status-research%20prototype-orange)](#project-status)
[![Evidence](https://img.shields.io/badge/evidence-required-success)](docs/EVIDENCE_GATES.md)
[![License](https://img.shields.io/badge/license-ECI%20Non--Commercial%20v1.0-blue)](LICENSE)

</div>

> **No evidence, no evolution.** A capability is promoted only after a measured
> baseline, an unseen test, independent review, and a recorded limit.

ECI is a research framework for building AI systems whose progress can be
inspected rather than merely announced. It combines deterministic tools,
independent evaluation, regression memory, and human control around probabilistic
models and multi-agent workflows.

> [!IMPORTANT]
> This is a **research prototype**. It does not claim AGI, consciousness,
> quantum advantage, a proven trading edge, production readiness, or accepted
> customer results.

## Why ECI?

Many agent systems can generate impressive activity while leaving the central
question unanswered: **what can the system do now that it could not do before,
and what independent evidence proves it?**

ECI is organised around that question.

| Principle | Operational meaning |
| --- | --- |
| Evidence before promotion | Claims need a baseline, measured delta, unseen test, and limits |
| Judge ≠ producer | The component that creates a result does not approve it |
| Fail closed | Missing, stale, malformed, or self-judged evidence blocks promotion |
| Negative results stay visible | Failed hypotheses become regression tests, not hidden embarrassment |
| Deterministic guardrails | Rules and validators constrain probabilistic model output |
| Human control | Automation does not silently expand its own authority |
| Public/private separation | Public research code is separated from private operational data |

## Public showcase

This repository is the public research surface of ECI. It contains framework
documentation, public-safe tools, synthetic demonstrations, and tests. Private
operations, customer material, credentials, internal strategy, and operational
memory are intentionally not published here.

### Included public components

- [`src/eci_evidence/claim_gate.py`](src/eci_evidence/claim_gate.py) —
  fail-closed verification of progress claims.
- [`src/eci_evidence/csv_tools.py`](src/eci_evidence/csv_tools.py) —
  deterministic CSV utilities, including Persian Excel conventions.
- [`src/eci_evidence/public_demo.py`](src/eci_evidence/public_demo.py) —
  a small synthetic evidence-gate demonstration with no external data.
- [`docs/EVIDENCE_GATES.md`](docs/EVIDENCE_GATES.md) — evidence policy and
  honest limits.
- [`docs/PUBLIC_ARCHITECTURE.md`](docs/PUBLIC_ARCHITECTURE.md) — public
  architecture and boundary model.
- [`docs/PUBLIC_SHOWCASE.md`](docs/PUBLIC_SHOWCASE.md) — what is public, what
  remains private, and how to evaluate the work.
- [`examples/synthetic_evidence_demo.py`](examples/synthetic_evidence_demo.py) —
  runnable synthetic example.
- [`tests/test_public_showcase.py`](tests/test_public_showcase.py) — regression
  tests for the public demonstration.

## Quick start

The public evidence demo uses only the Python standard library.

```bash
git clone https://github.com/Arash-Mansourpour/ECI-Framework.git
cd ECI-Framework
PYTHONPATH=src python examples/synthetic_evidence_demo.py
```

Expected shape of the output:

```json
{
  "accepted_claims": 1,
  "blocked_claims": 2,
  "synthetic": true
}
```

Run the focused public tests:

```bash
PYTHONPATH=src python -m pytest \
  tests/test_claim_gate.py \
  tests/test_public_showcase.py -q
```

> The wider research codebase has optional heavy dependencies. The synthetic
> evidence demo is intentionally dependency-free so the core idea can be
> inspected quickly.

## The evidence loop

```text
Problem
  → baseline measurement
  → hypothesis
  → isolated experiment
  → unseen test
  → independent review
  → regression record
  → promote, revise, or reject
```

A result is not treated as progress merely because it is new, large, automated,
or confidently described. It must survive comparison with what came before.

## Research areas

- Multi-agent governance and independent evaluation
- Persian natural language processing
- Continual learning with regression tests
- Causal failure memory
- Deterministic tools around probabilistic models
- Reproducible experiments and evidence ledgers
- Human-controlled autonomous workflows

## Project status

| Area | Honest status |
| --- | --- |
| Public evidence tools | Research prototype with focused tests |
| Synthetic demonstrations | Available; synthetic data only |
| Wider framework | Experimental research code |
| Production deployment | Not claimed |
| AGI / consciousness | Not claimed |
| Commercial results | Not claimed in this repository |

## Public/private boundary

**Public:** framework concepts, documentation, public-safe code, synthetic
examples, and tests.

**Private:** operational data, credentials, customer information, internal
strategy, private memory, and non-public system state.

This boundary is deliberate. Openness should improve scrutiny without exposing
people, customers, or operational security.

## Contributing

Contributions should include:

1. A clear problem statement.
2. A baseline or reproduction case.
3. Tests for the changed behaviour.
4. Honest limits and failure modes.
5. No private data, credentials, or unverifiable capability claims.

See [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Citation

If you reference this work, please cite the repository and its author,
**Arash Mansourpour**. Machine-readable citation metadata is available in
[`CITATION.cff`](CITATION.cff).

## License

This repository is distributed under the existing
[**ECI Non-Commercial License v1.0**](LICENSE). Commercial use requires prior
written permission from the copyright holder. Please read the license before
reuse or redistribution.

---

<div align="center">

**ECI Framework — Eternal Codex Infinitus**

Original author and copyright holder: **Arash Mansourpour**

</div>
