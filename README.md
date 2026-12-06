# TaskFlow Bot v2.0
AI-assisted Python learning project for Ismatullayev Kamronbek.
Private-chat task management with deadlines, per-user SQLite storage and completion.

## Run
Python 3.10+.
Install python-telegram-bot using pip. Set BOT_TOKEN in your local environment, never in Git.
Run python task_bot_v2.py. Commands: /start, /add Learn Python | 2026-12-10, /tasks, /done 1.
Keep database files private.

## Modules
task_models.py validates tasks; task_storage.py manages SQLite; task_service.py
contains business logic; task_handlers.py processes commands; task_bot_v2.py
connects Telegram; test_tasks_v2.py verifies offline behavior.

Run python -m unittest discover -v. Live Telegram requires a token; original code remains available.
