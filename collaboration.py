
def extract_information(task):
    """ResearchBot: extract useful information from the task."""

    sentences = [
        sentence.strip()
        for sentence in task.replace("\n", ".").split(".")
        if sentence.strip()
    ]

    return {
        "agent": "ResearchBot",
        "role": "Research Specialist",
        "findings": sentences,
        "status": "completed"
    }


def analyse_information(research):
    """AnalysisBot: identify priorities and key points."""

    findings = research["findings"]

    return {
        "agent": "AnalysisBot",
        "role": "Data Analyst",
        "key_points": findings,
        "total_points": len(findings),
        "status": "completed"
    }


def create_report(analysis):
    """WriterBot: create a structured report."""

    points = analysis["key_points"]

    report = "AIKYA COLLABORATION REPORT\n\n"
    report += "Key Findings:\n"

    for index, point in enumerate(points, start=1):
        report += f"{index}. {point}\n"

    report += f"\nTotal points analysed: {analysis['total_points']}"

    return {
        "agent": "WriterBot",
        "role": "Report Writer",
        "final_report": report,
        "status": "completed"
    }


def verify_report(report):
    """VerifyBot: check report completeness."""

    content = report["final_report"]

    checks = {
        "Has report title": "AIKYA COLLABORATION REPORT" in content,
        "Has key findings": "Key Findings:" in content,
        "Has analysed points": report["status"] == "completed"
    }

    return {
        "agent": "VerifyBot",
        "checks": checks,
        "passed": all(checks.values()),
        "status": "completed"
    }
