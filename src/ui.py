import asyncio
import json
import threading
from flask import Flask, jsonify, request
import requests
import websockets

app = Flask(__name__)
BOARD_URL = "http://127.0.0.1:5001"
CLIENTS = set()
LOOP = asyncio.new_event_loop()

async def ws_handler(websocket):
    CLIENTS.add(websocket)
    try:
        async for _ in websocket:
            pass
    finally:
        CLIENTS.discard(websocket)

async def broadcast(payload):
    if CLIENTS:
        message = json.dumps({"event": "state_updated", **payload}, ensure_ascii=False)
        await asyncio.gather(*(ws.send(message) for ws in list(CLIENTS)), return_exceptions=True)

def run_ws_server():
    asyncio.set_event_loop(LOOP)
    async def main():
        async with websockets.serve(ws_handler, "127.0.0.1", 8765):
            await asyncio.Future()
    LOOP.run_until_complete(main())

@app.route("/games/<int:game_id>/move", methods=["POST"])
def proxy_move(game_id):
    resp = requests.post(f"{BOARD_URL}/games/{game_id}/move", json=request.get_json(force=True), timeout=3)
    state = resp.json()
    if resp.status_code == 200:
        asyncio.run_coroutine_threadsafe(broadcast(state), LOOP)
    return jsonify(state), resp.status_code

if __name__ == "__main__":
    threading.Thread(target=run_ws_server, daemon=True).start()
    app.run(port=5004)
