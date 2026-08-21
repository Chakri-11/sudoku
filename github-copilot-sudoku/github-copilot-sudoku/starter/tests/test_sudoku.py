from copy import deepcopy
from app import app
from sudoku_logic import count_solutions, generate_puzzle, valid

def test_each_difficulty_has_unique_solution():
    for level in ("easy", "medium", "hard"):
        puzzle, solution = generate_puzzle(level)
        assert count_solutions(deepcopy(puzzle)) == 1
        assert all(valid(solution, r, c, solution[r][c]) for r in range(9) for c in range(9))

def test_difficulties_adjust_clues():
    counts=[]
    for level in ("easy", "medium", "hard"):
        puzzle,_=generate_puzzle(level); counts.append(sum(bool(v) for row in puzzle for v in row))
    assert counts[0] > counts[1] > counts[2]

def test_routes():
    client=app.test_client()
    assert client.get('/').status_code == 200
    data=client.get('/api/puzzle?difficulty=easy').get_json()
    assert len(data['puzzle']) == 9
    assert client.get('/api/puzzle?difficulty=impossible').status_code == 400

def test_check_endpoint():
    puzzle, solution=generate_puzzle('easy')
    result=app.test_client().post('/api/check',json={'board':solution,'solution':solution}).get_json()
    assert result == {'complete': True, 'incorrect': []}
