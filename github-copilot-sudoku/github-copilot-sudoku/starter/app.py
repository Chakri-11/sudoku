"""Flask entry point for Sudoku."""
from flask import Flask, jsonify, render_template, request
from sudoku_logic import board_is_valid, generate_puzzle

app = Flask(__name__)

@app.get("/")
def index(): return render_template("index.html")

@app.get("/api/puzzle")
def puzzle():
    try:
        difficulty = request.args.get("difficulty", "medium").lower()
        grid, solution = generate_puzzle(difficulty)
        return jsonify({"puzzle": grid, "solution": solution, "difficulty": difficulty})
    except ValueError as exc: return jsonify({"error": str(exc)}), 400

@app.post("/api/check")
def check():
    data = request.get_json(silent=True) or {}
    board, solution = data.get("board"), data.get("solution")
    if not board_is_valid(board) or not board_is_valid(solution): return jsonify({"error": "Invalid board data"}), 400
    incorrect = [[r, c] for r in range(9) for c in range(9) if board[r][c] and board[r][c] != solution[r][c]]
    complete = all(board[r][c] == solution[r][c] for r in range(9) for c in range(9))
    return jsonify({"incorrect": incorrect, "complete": complete})

@app.errorhandler(404)
def missing(_): return jsonify({"error": "Resource not found"}), 404

if __name__ == "__main__": app.run(debug=True)
