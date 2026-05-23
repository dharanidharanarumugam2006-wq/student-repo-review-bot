def review_code(content):

    issues = []

    # Check comments
    if "#" not in content:
        issues.append("Code comments are missing")

    # Check test cases
    if "test" not in content.lower():
        issues.append("Test cases not found")

    # Check main function
    if "main" not in content.lower():
        issues.append("Main function not detected")

    # Large file check
    if len(content) > 5000:
        issues.append("Large file detected")

    return issues