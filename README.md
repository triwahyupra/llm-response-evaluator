# LLM Response Evaluator

A simple human-evaluation tool for comparing two AI responses to the same prompt. Score each response against a rubric, see which one wins, and export your results as CSV.

**Live demo:** _add your Streamlit Cloud link here_

## Screenshots

| Enter a prompt and two responses | Score each criterion | See the results |
|---|---|---|
| ![Inputs](assets/01-inputs.png) | ![Scores](assets/02-scores.png) | ![Results](assets/03-results.png) |

## Features

- Side-by-side comparison of two responses
- 5 criteria scored 1 to 5: Accuracy, Relevance, Instruction Following, Clarity, Safety
- Average score, quality percentage, and winner for each evaluation
- One-click copy of the results summary
- Evaluation history table with CSV download
- Input validation (empty fields are rejected)

## Example

Prompt: *"Why are coral reefs important?"*

| | Response A | Response B |
|---|---|---|
| Text | Supports marine biodiversity and protects coastal communities from waves | Beautiful ecosystems that attract tourists |
| Average | 4.2 / 5 | 2.8 / 5 |
| Quality | 84% | 56% |

**Winner: Response A.** Response B is not wrong, but it ignores the ecological and protective value the question was really asking about, so it scored low on Relevance (2/5).

The full row is in [`sample_data/coral_reef_evaluation.csv`](sample_data/coral_reef_evaluation.csv).

## Scoring

- **Average score** = mean of the 5 criterion scores (1 to 5)
- **Quality score** = average ÷ 5 × 100
- Full scoring definitions are in [`rubric.md`](rubric.md)

## Run locally

```powershell
git clone https://github.com/triwahyupra/llm-response-evaluator.git
cd llm-response-evaluator
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m streamlit run app.py
```

Run the tests:

```powershell
python -m pytest tests
```

## Project structure

```
├── app.py            # Streamlit interface
├── scoring.py        # Scoring and validation logic
├── rubric.md         # Evaluation rubric
├── tests/            # Unit tests
├── sample_data/      # Example evaluation exports
└── assets/           # Screenshots
```

## Tech

Python, Streamlit, pandas, pytest

## What I learned / next steps

- Designing a rubric matters as much as the code: clear score definitions make evaluations consistent.
- Ideas to add: a per-criterion comparison chart, weighted criteria, loading a CSV of prompts to evaluate in bulk, and saving history between sessions.

## License

MIT
