from eci_evidence.claim_gate import verify_claim

def test_empty_claim_fails_closed():
    result = verify_claim({})
    assert result["verdict"] == "FAIL"
    assert result["label"] == "NO_VERIFIED_PROGRESS"

def test_self_judging_rejected():
    result = verify_claim({"claim":"improved capability measurably","producer":"team","judge":"team","judge_independent":True})
    assert "judge_equals_producer" in result["reasons"]
