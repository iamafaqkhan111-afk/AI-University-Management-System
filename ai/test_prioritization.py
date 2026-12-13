
def prioritize_tests(changed_files, previous_failures):

    priority = []

    # If application code changes
    if "app.py" in changed_files:
        priority.extend([
            "test_registration.py",
            "test_ai_generated.py"
        ])

    # If registration tests change
    if "tests/test_registration.py" in changed_files:
        priority.append("test_registration.py")

    # If AI tests change
    if "tests/test_ai_generated.py" in changed_files:
        priority.append("test_ai_generated.py")

    # Run previously failed tests first
    priority = list(dict.fromkeys(
        previous_failures + priority
    ))

    return priority


if __name__ == "__main__":

    changed_files = ["app.py"]

    previous_failures = ["test_ai_generated.py"]

    result = prioritize_tests(
        changed_files,
        previous_failures
    )

    print("Prioritized Test Cases:")

    for test in result:
        print(test)
