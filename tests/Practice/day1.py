# code1
# print("Hello, I am learning Python")

# code2
# name = input("Enter your name: ")
# age = input("Enter your age: ")
# city = input("Enter your city: ")
# job_title = input("Enter your job title: ")
# is_employed = False
# print (f"My name is {name}, I am {age} years old, I live in {city}, and I worked as a {job_title}.")

# code3
# message = "Test passed successfully"

# print(len(message))           # how many characters
# print(message.upper())        # ALL CAPS
# print(message.lower())        # all small
# print(message.replace("passed", "failed"))  # swap a word
# print(message.startswith("Test"))  # True or False
# print("successfully" in message)  # True or False

# code4
# total_tests=10
# passed=8
# failed=total_tests-passed
# pass_rate=(passed/total_tests)*100
# print(f"Total tests: {total_tests}")
# print(f"Passed: {passed}")
# print(f"Failed: {failed}")
# print(f"Pass Rate: {pass_rate:.2f}%")

# code5
# pass_rate = 50
# if pass_rate >= 90:
#     print("Build is READY for release")
# elif pass_rate >= 70:
#     print("Build needs review before release")
# else:
#     print("Build is BLOCKED - too many failed tests")

# code6
# test_cases = ["Login Test", "Signup Test", "Checkout Test", "Profile update Test"]

# print(test_cases[0])  # prints the first test case
# print(test_cases[1])  # prints the second test case
# print(test_cases[-1])  # prints the last test case

# test_cases.append("Logout Test")  # adds a new test case to the list
# print(test_cases)  # prints the updated list of test cases
# print(test_cases[-1])
# print(len(test_cases))

# test_cases.remove("Profile update Test")  # removes a test case from the list
# print(test_cases)  # prints the updated list of test cases

#code7
# test_cases = ["Login Test", "Signup Test", "Checkout Test", "Profile update Test"]
# for test in test_cases[0:1]:  # iterate through the first three test cases
#     print("Running test case:", test[:3])  # prints the first five characters of each test case

#code8
# attempts = 0
# while attempts < 3:
#     print("Attempting to run the test case...", attempts + 1)
#     attempts = attempts + 1

# print("All attempts completed.")

#code9
# def check_pass_rate(passed,total):
#     return (passed/total)*100
#     if rate >= 90:
#         return "PASSED"
#     else:
#         return "FAILED"
# result1 = check_pass_rate(80,100)
# result2 = check_pass_rate(40,100)

# print(result1)
# print(result2)

#code10
# bug = {
#     "id": "BUG-101",
#     "title": "Login button not working",
#     "severity": "Critical",
#     "status": "Open"
# }

# print(bug["title"])
# print(bug["severity"])

# bug["severity"] = "Fixed"
# print(bug)

#code11
# def run_test_suits(test_cases):
#     passed = []
#     failed = []
#     for test in test_cases:
#         if "login" in test or "search" in test:
#             passed.append(test)
#         else:
#             failed.append(test)

#     print("==== TEST RESULTS ====")
#     print("PASSED:", len(passed))
#     print("FAILED:", len(failed))

#     for f in failed:
#         print(" FAILED:", f)

# my_tests = ["login test", "signup test", "search test", "checkout test", "profile update test"]
# run_test_suits(my_tests)

#code12
# with open(r"tests\Practice\textfiles\test.txt", "r") as file:
#     content = file.read()
#     print(content)

#code13
# results = ["Test1: Passed", "Test2: Failed", "Test3: Passed"]
# with open("tests\\Practice\\textfiles\\test.txt", "a") as file:
#     for result in results:
#         file.write(result + "\n")

# print("Results written to file successfully.")

#code14
# def divide(a, b):
#     try:
#         result = a / b
#         return result
#     except ZeroDivisionError:
#         print("Error: cannot divide by zero")
#         return None

# print(divide(10, 2))
# print(divide(10, 0))

#code15
# import random
# with open("tests\\Practice\\textfiles\\test.txt", "r") as file:
#     test_cases = file.readlines()
# results=[]
# for test in test_cases:
#     test = test.strip()
#     print("Running:", test)
#     result = random.choice(["PASS", "FAIL"])
#     results.append(test + ' - ' + result)

# with open("tests\\Practice\\textfiles\\results.txt", "w") as file:
#     for result in results:
#         file.write(result + "\n")

# print("Test results written to results.txt successfully.")

#code16
critical_keywords = ["crashes", "freezes", "fails", "does not load"]
def is_critical(bug):
    for keyword in critical_keywords:
        if keyword in bug:
            return True
    return False

with open("tests\\Practice\\textfiles\\bugs.txt", "r") as file:
    bugs = file.readlines()

report = []
critical_count = 0
normal_count = 0

print("Processing bugs...\n")

for bug in bugs:
    bug = bug.strip()
    if is_critical(bug):
        label = "[Critical] "
        critical_count += 1
    else:
        label = "[Normal] "
        normal_count += 1

    line = "Bug: " + bug
    print(label + line)
    report.append(label + bug)


print("\nTotal bugs :", len(bugs))
print("Critical bugs :", critical_count)
print("Normal bugs :", normal_count)

with open("tests\\Practice\\textfiles\\bug_report.txt", "w") as file:
    file.write("=== BUG REPORT ===\n")
    for bug in report:
        file.write(bug + "\n")
    file.write("\nTotal bugs: " + str(len(bugs)) + "\n")
    file.write("Critical bugs: " + str(critical_count) + "\n")
    file.write("Normal bugs: " + str(normal_count) + "\n")
