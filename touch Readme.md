 Telegram Bot with Logging 

Telegram-бот , который  записывает логирование действий в файл и к. Бот  готов к запуску через Docker.

Для запуска бота вам понадобится только установленный Docker.

1. **Клонируйте репозиторий:**
   ```bash
   git clone https://github.com
   cd ВАШ_РЕПОЗИТОРИЙ
   ```



2. **Соберите Docker-образ:**
   ```bash
   docker build -t my-tg-bot .
   ```

3. **Запустите контейнер:**
   ```bash
   docker run -d --name tg_bot_instance my-tg-bot
   ```

 `tg_log_bot.py` — основной код бота.
 `Dockerfile` — инструкция для сборки контейнера.
 `requirements.txt` — список необходимых библиотек.
 `.env` —  хранит токен  который выдается отдельно в телеграмме.
 `bot_log.txt` — файл, в который пишутся логи (внутри контейнера).