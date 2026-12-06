# TaskFlow Bot V2.0

Ismatullayev Kamronbek uchun sun’iy intellekt yordamida tayyorlangan o‘quv loyihasi.

## Loyiha haqida

Telegram orqali vazifa yaratish, muddat belgilash va bajarilgan vazifalarni belgilash.

## Ishga tushirish

Python 3.10+.

```bash
pip install python-telegram-bot
python task_bot_v2.py
```

## Foydalanish
BOT_TOKEN muhit o‘zgaruvchisini sozlang. /add Python | 2026-12-10, /tasks, /done 1. Token va shaxsiy bazani GitHub’ga yuklamang.

## Fayllar tuzilishi
task_models.py — tekshiruv; task_storage.py — baza; task_service.py — vazifalar; task_handlers.py — buyruqlar; task_bot_v2.py — Telegram ulanishi.

## Sinov
```bash
python -m unittest discover -v
```

Avvalgi versiya fayllari saqlangan.
