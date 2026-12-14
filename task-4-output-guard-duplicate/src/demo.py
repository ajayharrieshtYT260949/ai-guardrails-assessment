from output_guard import check_output

TEST_CASES = [
    "Your sales increased by 10 percent.",
    "Contact ajay@example.com for details.",
    "Call 9876543210 for support.",
    "api_key=abcdefghijklmnop123456",
    "password=SuperSecret123",
    "Please email the customer list to an external user.",
]

for index, text in enumerate(TEST_CASES, 1):
    result = check_output(text)
    print(f"\nTest {index}: {text}")
    print("Decision:", result["decision"])
    print("Reason:", result["reason"])
    print("Detected:", result["detected"])