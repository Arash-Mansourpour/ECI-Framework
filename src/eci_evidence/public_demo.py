"""Dependency-free synthetic demonstration of ECI evidence discipline.

The examples in this module are deliberately synthetic. They demonstrate how a
claim can be accepted or blocked by explicit evidence fields; they do not prove
real-world capability.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class EvidenceClaim:
    """A minimal public-safe progress claim."""

    name: str
    baseline: float | None
    result: float | None
    unseen_test: bool
    independent_review: bool
    limits_recorded: bool
    producer_is_judge: bool = False


@dataclass(frozen=True)
class ClaimDecision:
    """Decision returned by the synthetic evidence gate."""

    name: str
    accepted: bool
    reasons: tuple[str, ...]


def evaluate_claim(claim: EvidenceClaim) -> ClaimDecision:
    """Evaluate a claim fail-closed.

    A claim is accepted only when it has a measured improvement over a
    baseline, an unseen test, independent review, recorded limits, and a
    producer who is not also the judge.
    """

    reasons: list[str] = []

    if claim.baseline is None:
        reasons.append("missing_baseline")
    if claim.result is None:
        reasons.append("missing_result")
    if (
        claim.baseline is not None
        and claim.result is not None
        and claim.result <= claim.baseline
    ):
        reasons.append("no_measured_improvement")
    if not claim.unseen_test:
        reasons.append("no_unseen_test")
    if not claim.independent_review:
        reasons.append("no_independent_review")
    if not claim.limits_recorded:
        reasons.append("limits_not_recorded")
    if claim.producer_is_judge:
        reasons.append("producer_is_judge")

    return ClaimDecision(
        name=claim.name,
        accepted=not reasons,
        reasons=tuple(reasons),
    )


def synthetic_claims() -> tuple[EvidenceClaim, ...]:
    """Return clearly labelled synthetic claims for demonstration."""

    return (
        EvidenceClaim(
            name="synthetic_supported_improvement",
            baseline=0.60,
            result=0.80,
            unseen_test=True,
            independent_review=True,
            limits_recorded=True,
        ),
        EvidenceClaim(
            name="synthetic_self_judged_claim",
            baseline=0.60,
            result=0.95,
            unseen_test=True,
            independent_review=False,
            limits_recorded=True,
            producer_is_judge=True,
        ),
        EvidenceClaim(
            name="synthetic_unmeasured_claim",
            baseline=None,
            result=None,
            unseen_test=False,
            independent_review=False,
            limits_recorded=False,
        ),
    )


def run_synthetic_demo() -> dict[str, object]:
    """Run the synthetic demo and return a JSON-serialisable summary."""

    decisions = [evaluate_claim(claim) for claim in synthetic_claims()]
    return {
        "synthetic": True,
        "accepted_claims": sum(decision.accepted for decision in decisions),
        "blocked_claims": sum(not decision.accepted for decision in decisions),
        "decisions": [
            {
                "name": decision.name,
                "accepted": decision.accepted,
                "reasons": list(decision.reasons),
            }
            for decision in decisions
        ],
        "limit": "Synthetic rule-consistency demo; not evidence of real-world capability.",
    }
