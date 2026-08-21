# GitHub Copilot Sudoku

A refactored Flask Sudoku game meeting the Udacity project requirements: unique puzzles, Easy/Medium/Hard levels, locked clues, live conflict feedback, Check and Hint controls, timer, persistent Top 10 scores, responsive layout, alternating 3x3 colors, and light/dark themes.

## Run
```bash
cd starter
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
Open `http://127.0.0.1:5000`.

## Test
```bash
cd starter
pytest -q
```

## Screenshot checklist
Add screenshots to `Screenshots/` showing both the prompt and Copilot response:
- `initial_tests.png`
- `unique_solution_prompt.png`
- `top_10_local_storage_prompt.png`
- `alternating_squares_prompt.png`
- `evaluated_or_rejected_suggestion.png`

The final screenshot should show an instance where a Copilot suggestion was reviewed, adjusted, or rejected.
