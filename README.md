\# Игра «Крестики-нолики» (Вариант № 6)



Модульное веб-приложение с интеграцией по подходу `REST API + WebSocket`.



\## Структура проекта

\- `src/board.py` — состояние поля 3×3 и обработка ходов (порт 5001)

\- `src/players.py` — регистрация игроков и назначение символов `X` / `O` (порт 5002)

\- `src/rules.py` — проверка победы и ничьей (порт 5003)

\- `src/ui.py` — REST-шлюз (порт 5004) и WebSocket-рассылка (порт 8765)

\- `tests/test\_integration.py` — интеграционный тест партии через REST + WebSocket

\- `docs/architecture.md` — описание архитектуры и API-контрактов



\## Запуск и тестирование

1\. Запустить четыре модуля: `python src/players.py`, `python src/rules.py`, `python src/board.py`, `python src/ui.py`

2\. Выполнить интеграционный тест: `pytest tests/test\_integration.py -v`



