# Архитектура и интеграция (REST API + WebSocket)

- players (:5002): POST /players, GET /players/<id>
- rules (:5003): POST /rules/check
- board (:5001): POST /games, GET /games/<id>, POST /games/<id>/move
- ui (:5004, WS :8765): POST /games/<id>/move, event state_updated

REST API отвечает за синхронную проверку игрока, очередности хода и правил.
WebSocket мгновенно рассылает обновленное состояние поля клиентам.
