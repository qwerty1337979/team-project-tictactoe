from flask import Flask, jsonify, request
import requests

app = Flask(__name__)
PLAYERS_URL = "http://127.0.0.1:5002"
RULES_URL = "http://127.0.0.1:5003"
GAMES = {}

@app.route("/games", methods=["POST"])
def create_game():
    data = request.get_json(force=True)
    game_id = len(GAMES) + 1
    game = {"game_id": game_id, "player_x": data["player_x"], "player_o": data["player_o"], "grid": [["" for _ in range(3)] for _ in range(3)], "next_turn": "X", "winner": None, "is_draw": False, "status": "active"}
    GAMES[game_id] = game
    return jsonify(game), 201

@app.route("/games/<int:game_id>", methods=["GET"])
def get_game(game_id):
    game = GAMES.get(game_id)
    if not game:
        return jsonify({"error": "Game not found"}), 404
    return jsonify(game), 200

@app.route("/games/<int:game_id>/move", methods=["POST"])
def make_move(game_id):
    game = GAMES.get(game_id)
    if not game:
        return jsonify({"error": "Game not found"}), 404
    if game["status"] != "active":
        return jsonify({"error": "Game finished"}), 400
    data = request.get_json(force=True)
    player_resp = requests.get(f"{PLAYERS_URL}/players/{data['player_id']}", timeout=3)
    if player_resp.status_code != 200:
        return jsonify({"error": "Unknown player"}), 400
    symbol = player_resp.json()["symbol"]
    row, col = data["row"], data["col"]
    if symbol != game["next_turn"]:
        return jsonify({"error": "Wrong turn"}), 400
    if not (0 <= row < 3 and 0 <= col < 3) or game["grid"][row][col] != "":
        return jsonify({"error": "Invalid cell"}), 400
    game["grid"][row][col] = symbol
    rule = requests.post(f"{RULES_URL}/rules/check", json={"grid": game["grid"]}, timeout=3).json()
    game["winner"] = rule["winner"]
    game["is_draw"] = rule["is_draw"]
    if rule["winner"] or rule["is_draw"]:
        game["status"] = "finished"
    else:
        game["next_turn"] = "O" if symbol == "X" else "X"
    return jsonify(game), 200

if __name__ == "__main__":
    app.run(port=5001)
