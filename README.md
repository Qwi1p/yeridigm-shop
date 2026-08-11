# Yeridigm Shop — стартовая версия

### Установка
Нужен Python 3.11+.

```bash
pip install -r requirements.txt
```

### Настройка
Скопируй `.env.example` в `.env`.

Вставь:
- BOT_TOKEN — токен бота от BotFather
- WEBAPP_URL — HTTPS-адрес Mini App

### Запуск Mini App
```bash
uvicorn server:app --host 0.0.0.0 --port 8000
```

### Запуск бота
Во втором терминале:
```bash
python bot.py
```

Это стартовый каркас: бот открывает Mini App, а Mini App показывает категории.

Оплата и автоматическая выдача пока НЕ подключены. Их лучше добавлять следующим этапом после выбора хостинга и поставщиков/API.
