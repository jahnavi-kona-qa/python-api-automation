# # task1
# name = input("Enter your name: ")
# job_title = input("Enter your job title: ")
# city = input("Enter your current city: ")
# print(f"My name is {name}, I work as a {job_title}, and I live in {city}.")

# # task2
# sentence = "I am a test engineer"
# print(sentence.upper())
# print(len(sentence))
# print("test" in sentence)

# # task3
# test_score = 47
# if test_score >= 80:
#     print("You passed the test! Congratulations!")
# elif test_score  >= 50 and test_score <= 80:
#     print("You need to review and try again.")
# else:
#     print("You failed the test. Better luck next time!")

# task4
test_cases = ["Login", "Signup", "Add to cart", "order", "Checkout", "payment"]
test_cases.append("remove item")
print(test_cases)
test_cases.remove("order")
print(test_cases)
print(len(test_cases))
for test in test_cases:
    if len(test) > 5:
        print(test)


