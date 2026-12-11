from classifier import demo_classify
from schemas import TriageRequest, TriageResult
from pydantic import ValidationError
import pytest

def test_billing_routes_to_payments():
    result=demo_classify("I was charged twice and need a refund.")
    assert result["category"]=="Billing"
    assert result["team"]=="Payments team"

def test_bug_routes_to_technical():
    result=demo_classify("The app crashes on startup.")
    assert result["category"]=="Bug report"
    assert result["team"]=="Technical support"

def test_account_routes_correctly():
    result=demo_classify("I cannot reset my password.")
    assert result["category"]=="Account"
    assert result["team"]=="Account team"

def test_request_length_validation():
    with pytest.raises(ValidationError):
        TriageRequest(text="no")

def test_invalid_priority_is_rejected():
    with pytest.raises(ValidationError):
        TriageResult(category="Billing",priority="P9",sentiment="Neutral",
                     team="Payments team",reply="Please contact support.",model_mode="demo")
