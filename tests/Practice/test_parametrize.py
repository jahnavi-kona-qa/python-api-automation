import pytest

def check_suite_result(passed, total):
    percentage = (passed / total) * 100
    if percentage >= 80:
        return "PASS"
    else:
        return "FAIL"

@pytest.mark.parametrize("passed, total, expected", [
    (90,100, "PASS"),
    (75,100, "FAIL"),
    (80,100, "PASS"),
    (0,100, "FAIL"),
    (100,100, "PASS"),
    (50,100, "FAIL"),

])
def test_suite_result(passed, total, expected):
    assert check_suite_result(passed, total) == expected