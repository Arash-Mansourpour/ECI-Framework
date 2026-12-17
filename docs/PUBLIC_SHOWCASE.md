# Public Showcase

ECI Framework is the public research surface of Evolutionary Cognitive
Intelligence by Arash Mansourpour.

## Purpose

The public repository exists so that ideas can be inspected, reproduced,
criticised, and improved. It is a showcase for:

- evidence-gated agent engineering;
- deterministic validation around probabilistic models;
- Persian NLP and applied AI research;
- synthetic demonstrations with explicit limits;
- tests that preserve negative results as regressions.

## What belongs here

- Framework documentation and architecture notes.
- Public-safe source code.
- Synthetic examples that contain no personal or customer data.
- Tests, benchmarks with disclosed methodology, and reproducible demos.
- Honest status labels: prototype, experiment, or research code.

## What does not belong here

- Credentials, tokens, private keys, or account identifiers.
- Customer data or confidential business material.
- Private operational memory, queues, or internal strategy.
- Trading instructions or claims of a proven market edge.
- Unverifiable claims about AGI, consciousness, or production readiness.

## How to evaluate this project

Start with the dependency-free synthetic demo:

```bash
PYTHONPATH=src python examples/synthetic_evidence_demo.py
PYTHONPATH=src python -m pytest tests/test_public_showcase.py -q
```

Then read:

1. [`EVIDENCE_GATES.md`](EVIDENCE_GATES.md)
2. [`PUBLIC_ARCHITECTURE.md`](PUBLIC_ARCHITECTURE.md)
3. The focused tests for the component you are evaluating.

## Claim discipline

A public claim should identify:

- the baseline;
- the measured change;
- the test conditions;
- whether the test was unseen during development;
- who or what independently reviewed it;
- known limits and failure modes.

If those elements are absent, the correct label is **unverified**, not
"advanced", "autonomous", or "intelligent".
