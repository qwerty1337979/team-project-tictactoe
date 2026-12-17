from flask import Flask, jsonify, request

app = Flask(__name__)

def evaluate_grid(grid):
    lines = (
        grid
        + [[grid[r][c] for r in range(3)] for c in range(3)]
        + [[grid[i][i] for i in range(3)], [grid[i][2 - i] for i in range(3)]]
    )
    for line in lines:
        if line[0] in ("X", "O") and line[0] == line[1] == line[2]:
            return line[0], False
    is_draw = all(cell in ("X", "O") for row in grid for cell in row)
    return None, is_draw

@app.route("/rules/check", methods=["POST"])
def check_rules():
    data = request.get_json(force=True)
    winner, is_draw = evaluate_grid(data.get("grid"))
    return jsonify({"winner": winner, "is_draw": is_draw}), 200

if __name__ == "__main__":
    app.run(port=5003)
