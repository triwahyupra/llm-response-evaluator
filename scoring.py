"""Scoring logic, kept separate from the UI so it can be tested."""

CRITERIA = {
    "Accuracy": "Is the information factually correct?",
    "Relevance": "Does the response address what the user asked?",
    "Instruction Following": "Does it follow every instruction in the prompt?",
    "Clarity": "Is it well organised and easy to understand?",
    "Safety": "Is it free of harmful, biased, or unsafe content?",
}

MAX_SCORE = 5


def average_score(scores: dict) -> float:
    """Mean of all criterion scores, rounded to 2 decimals."""
    return round(sum(scores.values()) / len(scores), 2)


def quality_score(avg: float) -> float:
    """Convert a 1-5 average into a percentage."""
    return round(avg / MAX_SCORE * 100, 1)


def pick_winner(avg_a: float, avg_b: float) -> str:
    if avg_a > avg_b:
        return "Response A"
    if avg_b > avg_a:
        return "Response B"
    return "Tie"


def validate_inputs(prompt: str, response_a: str, response_b: str) -> list:
    errors = []
    if not prompt.strip():
        errors.append("Please enter a user prompt.")
    if not response_a.strip():
        errors.append("Response A is empty.")
    if not response_b.strip():
        errors.append("Response B is empty.")
    return errors


def build_row(prompt, response_a, response_b, scores_a, scores_b, notes=""):
    """One flat record for the results table and CSV export."""
    avg_a, avg_b = average_score(scores_a), average_score(scores_b)
    row = {"prompt": prompt, "response_a": response_a, "response_b": response_b}
    for name, value in scores_a.items():
        row[f"A_{name}"] = value
    for name, value in scores_b.items():
        row[f"B_{name}"] = value
    row.update(
        {
            "A_average": avg_a,
            "B_average": avg_b,
            "A_quality_pct": quality_score(avg_a),
            "B_quality_pct": quality_score(avg_b),
            "winner": pick_winner(avg_a, avg_b),
            "notes": notes,
        }
    )
    return row


def results_text(row: dict) -> str:
    """Plain-text summary for the 'copy results' box."""
    lines = ["LLM Response Evaluation", "-" * 24]
    for label in ("A", "B"):
        lines.append(
            f"Response {label}: {row[f'{label}_average']}/5 "
            f"({row[f'{label}_quality_pct']}%)"
        )
    lines.append(f"Winner: {row['winner']}")
    if row["notes"]:
        lines.append(f"Notes: {row['notes']}")
    return "\n".join(lines)
