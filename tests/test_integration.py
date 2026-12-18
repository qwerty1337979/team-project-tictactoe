import asyncio
import json
import requests
import websockets

H = "127.0.0.1"


def test_full_game_x_wins_with_ws():
    p1 = requests.post(f"http://{H}:5002/players", json={"name": "Иван", "symbol": "X"}).json()
    p2 = requests.post(f"http://{H}:5002/players", json={"name": "Олег", "symbol": "O"}).json()
    game = requests.post(
        f"http://{H}:5001/games",
        json={"player_x": p1["id"], "player_o": p2["id"]},
    ).json()
    gid = game["game_id"]
    moves = [(p1["id"], 0, 0), (p2["id"], 0, 1), (p1["id"], 1, 1), (p2["id"], 0, 2), (p1["id"], 2, 2)]

    async def play():
        async with websockets.connect(f"ws://{H}:8765") as ws:
            last_state = None
            for pid, r, c in moves:
                resp = requests.post(
                    f"http://{H}:5004/games/{gid}/move",
                    json={"player_id": pid, "row": r, "col": c},
                )
                assert resp.status_code == 200
                last_state = json.loads(await asyncio.wait_for(ws.recv(), timeout=3))
            assert last_state["event"] == "state_updated"
            assert last_state["winner"] == "X"
            assert last_state["status"] == "finished"

    asyncio.run(play())
