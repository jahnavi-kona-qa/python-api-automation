def check_suite_result(passed, total):
    percentage = (passed / total) * 100
    if percentage >= 80:
        return "PASS"
    else:
        return "FAIL"

def test_high_pass_rate():
    assert check_suite_result(90, 100) == "PASS"

def test_low_pass_rate():
    assert check_suite_result(75, 100) == "FAIL"

def test_exact_boundary():
    assert check_suite_result(80, 100) == "PASS"

def test_zero_passed():
    assert check_suite_result(0, 100) == "FAIL"