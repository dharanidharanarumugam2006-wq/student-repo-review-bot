def generate_report(filename, issues):

    report = "Student Repo Review Report\n"
    report += "============================\n\n"

    report += f"File Name: {filename}\n\n"

    if issues:

        report += "Issues Found:\n"

        for i, issue in enumerate(issues, start=1):
            report += f"{i}. {issue}\n"

    else:
        report += "No issues found"

    return report