import pytest

@pytest.fixture
def sample_test_suite():
    return {
        "name": "Regression Suite",
        "passed": 90,
        "total": 100
    }

def test_suite_name(sample_test_suite):
    assert sample_test_suite["name"] == "Regression Suite"

def test_suite_pass_rate(sample_test_suite):
    rate = (sample_test_suite["passed"] / sample_test_suite["total"]) * 100
    assert rate == 90.0

def test_suite_has_failures(sample_test_suite):
    failed = sample_test_suite["total"] - sample_test_suite["passed"]
    assert failed == 10