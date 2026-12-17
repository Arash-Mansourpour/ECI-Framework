"""Regression tests for the public synthetic evidence showcase."""

from eci_evidence.public_demo import (
    EvidenceClaim,
    evaluate_claim,
    run_synthetic_demo,
)


def test_supported_synthetic_claim_is_accepted() -> None:
    decision = evaluate_claim(
        EvidenceClaim(
            name="supported",
            baseline=0.50,
            result=0.75,
            unseen_test=True,
            independent_review=True,
            limits_recorded=True,
        )
    )

    assert decision.accepted is True
    assert decision.reasons == ()


def test_self_judged_claim_is_blocked() -> None:
    decision = evaluate_claim(
        EvidenceClaim(
            name="self_judged",
            baseline=0.50,
            result=0.99,
            unseen_test=True,
            independent_review=False,
            limits_recorded=True,
            producer_is_judge=True,
        )
    )

    assert decision.accepted is False
    assert "producer_is_judge" in decision.reasons
    assert "no_independent_review" in decision.reasons


def test_unmeasured_claim_fails_closed() -> None:
    decision = evaluate_claim(
        EvidenceClaim(
            name="unmeasured",
            baseline=None,
            result=None,
            unseen_test=False,
            independent_review=False,
            limits_recorded=False,
        )
    )

    assert decision.accepted is False
    assert "missing_baseline" in decision.reasons
    assert "missing_result" in decision.reasons


def test_no_improvement_is_not_promoted() -> None:
    decision = evaluate_claim(
        EvidenceClaim(
            name="flat",
            baseline=0.80,
            result=0.80,
            unseen_test=True,
            independent_review=True,
            limits_recorded=True,
        )
    )

    assert decision.accepted is False
    assert decision.reasons == ("no_measured_improvement",)


def test_synthetic_demo_summary_is_explicitly_synthetic() -> None:
    summary = run_synthetic_demo()

    assert summary["synthetic"] is True
    assert summary["accepted_claims"] == 1
    assert summary["blocked_claims"] == 2
