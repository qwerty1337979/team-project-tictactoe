from flask import Flask, jsonify, request

app = Flask(__name__)
PLAYERS = {}

@app.route("/players", methods=["POST"])
def create_player():
    data = request.get_json(force=True)
    symbol = data.get("symbol")
    if symbol not in ("X", "O"):
        return jsonify({"error": "Symbol must be X or O"}), 400
    player_id = len(PLAYERS) + 1
    player = {"id": player_id, "name": data.get("name", f"Player {player_id}"), "symbol": symbol}
    PLAYERS[player_id] = player
    return jsonify(player), 201

@app.route("/players/<int:player_id>", methods=["GET"])
def get_player(player_id):
    player = PLAYERS.get(player_id)
    if not player:
        return jsonify({"error": "Player not found"}), 404
    return jsonify(player), 200

if __name__ == "__main__":
    app.run(port=5002)
